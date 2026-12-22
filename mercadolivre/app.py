"""Painel. Rodar: python3 app.py  ->  http://localhost:8765"""
import html
import secrets
import urllib.parse
from email import message_from_bytes
from email.policy import default
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import anuncio
import banco
import fornecedores

PORTA = 8765
CHAVE = secrets.token_urlsafe(24)  # impede que outros sites enviem formulários ao painel
LIMITE = 20_000_000
STATUS = {"bom": "Vale anunciar", "falta_mercado": "Ver preço no ML", "caro": "Caro demais",
          "pouco_estoque": "Pouco estoque", "risco": "Revisar regras", "sem_conta": "Pesado demais"}
BOTAO = {"nova": "Aprovar compra", "aprovada": "Já comprei", "comprada": "Foi despachado",
         "despachada": "Foi entregue"}
FORN = {"calcados": "Revenda de Calçados", "dinka": "Loja Dinka"}

e = lambda v: html.escape(str(v if v is not None else ""), quote=True)


def rs(c):
    if c is None:
        return "–"
    return ("-" if c < 0 else "") + "R$ " + f"{abs(c)/100:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


def link(url, texto):
    if not str(url).startswith(("https://", "http://")):
        return ""
    return f'<a href="{e(url)}" target="_blank" rel="noopener noreferrer">{texto}</a>'


def form(acao, corpo, classe=""):
    return (f'<form method="post" action="{acao}" enctype="multipart/form-data" class="{classe}">'
            f'<input type="hidden" name="chave" value="{CHAVE}">{corpo}</form>')


CSS = """
*{box-sizing:border-box}body{margin:0;background:#F3F5F9;color:#141A2A;font:15px/1.45 system-ui,sans-serif}
header{background:#0B1226;color:#fff}header div,main{max-width:1080px;margin:auto;padding:16px 20px}
header div{display:flex;gap:22px;align-items:center;flex-wrap:wrap}header b{font-size:18px;margin-right:auto}
header a{color:#B9C4DE;text-decoration:none;padding:6px 0;border-bottom:2px solid transparent}
header a.on{color:#fff;border-color:#5C8BFF}h1{font-size:24px;margin:14px 0 4px}h2{font-size:17px;margin:0 0 10px}
a{color:#1F55D0}.sub{color:#56607A;margin:0 0 18px}.nums{display:flex;flex-wrap:wrap;gap:28px;margin:0 0 20px}
.nums b{display:block;font-size:24px}.nums span{color:#56607A;font-size:13px}
.item{background:#fff;border:1px solid #DDE2EC;border-radius:10px;padding:14px;margin-bottom:10px;display:grid;
grid-template-columns:64px minmax(0,1fr) 300px 200px;gap:16px;align-items:center}
.item img,.sem{width:64px;height:64px;object-fit:contain;border-radius:6px;background:#EEF1F6}
.item strong{display:block}.min{font-size:13px;color:#56607A}.conta{font-variant-numeric:tabular-nums}
.conta b{font-size:18px}.tag{display:inline-block;font-size:12px;font-weight:600;padding:3px 9px;border-radius:20px;
background:#E7EAF1;color:#3C465E}.bom{background:#D9F2E3;color:#116036}.caro,.erro{background:#FBE1E1;color:#96211F}
.falta_mercado,.risco,.alerta{background:#FFF0CC;color:#704B00}form.linha{display:flex;gap:6px;margin-top:8px}
input,select,textarea{font:inherit;padding:8px 10px;border:1px solid #BBC3D3;border-radius:7px;width:100%;background:#fff;color:inherit}
button{font:inherit;font-weight:600;border:0;border-radius:7px;padding:9px 14px;background:#1F55D0;color:#fff;cursor:pointer;white-space:nowrap}
button.fraco{background:#E7EAF1;color:#28324A}:focus-visible{outline:3px solid #8FB0FF;outline-offset:1px}
.caixa{background:#fff;border:1px solid #DDE2EC;border-radius:10px;padding:18px;margin-bottom:14px}
.campos{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;align-items:end}label{font-size:13px;color:#3C465E}
.aviso{padding:11px 14px;border-radius:8px;margin-bottom:14px}.ok{background:#D9F2E3;color:#116036}
.filtros{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}.filtros a{text-decoration:none;padding:6px 12px;border-radius:20px;background:#E7EAF1;color:#28324A}
.filtros a.on{background:#141A2A;color:#fff}
@media(max-width:820px){.item{grid-template-columns:64px minmax(0,1fr)}.item>:nth-child(n+3){grid-column:1/-1}}
"""


def pagina(aba, corpo, aviso="", erro=""):
    menu = "".join(f'<a href="{u}" class="{"on" if u == aba else ""}">{t}</a>' for u, t in
                   [("/", "Produtos"), ("/vendas", "Vendas"), ("/catalogo", "Fornecedores"), ("/ajustes", "Ajustes")])
    msg = f'<div class="aviso ok">{e(aviso)}</div>' if aviso else ""
    msg += f'<div class="aviso erro" role="alert">{e(erro)}</div>' if erro else ""
    return (f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f'<title>Painel de vendas</title><style>{CSS}</style><header><div><b>Painel de vendas</b>{menu}</div></header>'
            f'<main>{msg}{corpo}</main></html>')


def produtos(db, q):
    cfg, filtro = banco.config(db), q.get("f", "")
    lista = [banco.analisar(p, cfg) for p in db.execute("SELECT * FROM produtos ORDER BY estoque DESC")]
    ordem = list(STATUS)
    lista.sort(key=lambda p: (not p["alerta"], ordem.index(p["status"])))
    conta = lambda s: sum(p["status"] == s for p in lista)
    filtros = [("", "Todos", len(lista)), ("aprovado", "Aprovados", sum(p["aprovado"] for p in lista))]
    filtros += [(k, v, conta(k)) for k, v in STATUS.items() if conta(k)]
    h = (f'<h1>Produtos</h1><p class="sub">Preço mínimo para sobrar {cfg["margem"]:g}% da venda, '
         'já com comissão, frete e imposto.</p><nav class="filtros">')
    h += "".join(f'<a class="{"on" if filtro == k else ""}" href="/?f={k}">{t} {n}</a>' for k, t, n in filtros) + "</nav>"
    if not lista:
        return h + '<div class="caixa">Nenhum produto ainda. <a href="/catalogo">Importar catálogo</a></div>'
    for p in lista:
        if filtro and not (p["aprovado"] if filtro == "aprovado" else p["status"] == filtro):
            continue
        img = (f'<img src="{e(p["imagem"])}" alt="" loading="lazy" referrerpolicy="no-referrer">'
               if p["imagem"].startswith("https://") else '<div class="sem"></div>')
        c, tag = p["conta"], f'<span class="tag {p["status"]}">{STATUS[p["status"]]}</span>'
        if p["aprovado"]:
            tag = '<span class="tag bom">Aprovado</span>'
        if p["alerta"]:
            tag += f' <span class="tag alerta">{e(p["alerta"])}</span>'
        if p["risco"]:
            tag += f'<div class="min">Pode exigir registro: “{e(p["risco"])}”</div>'
        nums = (f'<b>{rs(c["preco"])}</b> <span class="min">lucro {rs(c["lucro"])} ({c["margem"]:.0f}%)</span>'
                f'<div class="min">custo {rs(c["custo"])} · comissão {rs(c["comissao"])}<br>'
                f'frete {rs(c["frete"])} · imposto {rs(c["imposto"])}</div>') if c else "–"
        busca = "https://lista.mercadolivre.com.br/" + urllib.parse.quote(anuncio.titulo(p["nome"], 45).replace(" ", "-"))
        acao = form("/mercado", f'<input type="hidden" name="id" value="{p["id"]}"><input name="preco" inputmode="decimal" '
                    f'aria-label="Preço no Mercado Livre" placeholder="Preço no ML" value="{e(rs(p["preco_mercado"]) if p["preco_mercado"] else "")}">'
                    '<button class="fraco">OK</button>', "linha")
        h += (f'<div class="item">{img}<div><strong>{e(p["nome"])}</strong><span class="min">'
              f'{e(FORN.get(p["fornecedor"], p["fornecedor"]))} · {p["estoque"]} un. · {p["peso"]:.2f} kg · {link(p["link"], "fornecedor")}</span><br>{tag}</div>'
              f'<div class="conta">{nums}</div><div>{link(busca, "Pesquisar no ML")} · <a href="/anuncio?id={p["id"]}">Anúncio</a>{acao}</div></div>')
    return h


def tela_anuncio(db, q):
    p = banco.analisar(banco.produto(db, int(q.get("id", 0))), banco.config(db))
    preco = p["preco"] or p["minimo"]
    return (f'<h1>Anúncio</h1><p class="sub">{e(p["nome"])}</p><div class="caixa">' + form("/aprovar",
        f'<input type="hidden" name="id" value="{p["id"]}"><p><label>Título (até 60 letras)'
        f'<input name="titulo" maxlength="60" required value="{e(p["titulo"] or anuncio.titulo(p["nome"]))}"></label></p>'
        f'<p><label>Preço (mínimo {rs(p["minimo"])})<input name="preco" required value="{rs(preco) if preco else ""}"></label></p>'
        f'<p><label>Descrição<textarea name="texto" rows="16">{e(p["texto"] or anuncio.descricao(p))}</textarea></label></p>'
        '<button>Aprovar anúncio</button>') + "</div>")


def vendas(db, q):
    linhas = db.execute("""SELECT v.*, p.nome, p.link FROM vendas v JOIN produtos p ON p.id=v.produto_id
                           ORDER BY v.id DESC""").fetchall()
    validas = [v for v in linhas if v["etapa"] != "cancelada"]
    h = ('<h1>Vendas</h1><p class="sub">Cada venda só vira compra depois da sua aprovação.</p><div class="nums">'
         f'<div><b>{sum(v["etapa"] in ("nova", "aprovada") for v in validas)}</b><span>para comprar</span></div>'
         f'<div><b>{rs(sum(v["preco"] * v["quantidade"] for v in validas))}</b><span>vendido</span></div>'
         f'<div><b>{rs(sum(v["lucro"] or 0 for v in validas))}</b><span>lucro estimado das compras aprovadas</span></div></div>')
    for v in linhas:
        lucro = v["lucro"] if v["lucro"] is not None else banco.lucro_venda(db, v)
        oculto = f'<input type="hidden" name="id" value="{v["id"]}">'
        acao = ""
        if v["etapa"] in BOTAO:
            extra = '<input name="codigo" required placeholder="Nº no fornecedor" aria-label="Número do pedido no fornecedor">' if v["etapa"] == "aprovada" else ""
            acao = form("/avancar", oculto + extra + f'<button>{BOTAO[v["etapa"]]}</button>', "linha")
        if v["etapa"] in ("nova", "aprovada"):
            acao += form("/cancelar", oculto + '<button class="fraco">Cancelar</button>', "linha")
        forn = f' · fornecedor {e(v["pedido_fornecedor"])}' if v["pedido_fornecedor"] else ""
        h += (f'<div class="item"><div class="sem"></div><div><strong>{e(v["nome"])}</strong><span class="min">'
              f'Pedido {e(v["pedido_ml"])}{forn} · {link(v["link"], "abrir no fornecedor")}</span><br><span class="tag">{e(v["etapa"]).capitalize()}</span></div>'
              f'<div class="conta"><b>{v["quantidade"]} × {rs(v["preco"])}</b><div class="min">lucro estimado {rs(lucro)}</div></div><div>{acao}</div></div>')
    op = "".join(f'<option value="{p["id"]}">{e(p["titulo"])} – {rs(p["preco"])}</option>'
                 for p in db.execute("SELECT * FROM produtos WHERE aprovado=1 ORDER BY titulo"))
    if not op:
        return h + '<div class="caixa">Aprove um anúncio para registrar vendas.</div>'
    return h + '<div class="caixa"><h2>Registrar venda</h2>' + form("/venda",
        f'<label>Produto<select name="id">{op}</select></label><label>Nº do pedido no ML<input name="pedido" required></label>'
        '<label>Quantidade<input name="quantidade" type="number" min="1" value="1"></label>'
        '<label>Preço unitário<input name="preco" placeholder="usa o do anúncio"></label><button>Registrar</button>', "campos") + "</div>"


def catalogo(db, q):
    return ('<h1>Fornecedores</h1><p class="sub">Importar de novo atualiza custo e estoque sem perder aprovações.</p>'
            '<div class="caixa"><h2>Importar planilha</h2>' + form("/importar",
            '<label>Fornecedor<input name="fornecedor" required placeholder="calcados"></label>'
            '<label>Arquivo CSV<input type="file" name="arquivo" accept=".csv,.json" required></label><button>Importar</button>', "campos") +
            '<p class="min">Colunas: codigo, nome, custo, estoque, peso, descricao, imagem, link. Modelo em catalogos/modelo.csv. '
            'Use o nome <b>calcados</b> para somar os 10% de taxa da Revenda de Calçados.</p></div>')


def ajustes(db, q):
    c = banco.config(db)
    campos = [("margem", "Margem mínima sobre a venda (%)"), ("comissao", "Comissão do ML (%)"),
              ("imposto", "Imposto (%)"), ("estoque_min", "Estoque mínimo")]
    return ('<h1>Ajustes</h1><p class="sub">Confira a comissão da sua categoria: Clássico 10 a 14%, Premium 15 a 19%.</p><div class="caixa">'
            + form("/ajustes", "".join(f'<label>{t}<input name="{k}" type="number" step="0.1" min="0" value="{c[k]:g}"></label>'
                                       for k, t in campos) + "<button>Salvar</button>", "campos") + "</div>")


TELAS = {"/": produtos, "/anuncio": tela_anuncio, "/vendas": vendas, "/catalogo": catalogo, "/ajustes": ajustes}


def executar(db, rota, d):
    """Devolve (tela de destino, mensagem)."""
    pid = int(d.get("id") or 0)
    if rota == "/mercado":
        banco.produto(db, pid)
        db.execute("UPDATE produtos SET preco_mercado=? WHERE id=?", (fornecedores.dinheiro(d.get("preco")) or None, pid))
        db.commit()
        return "/", "Preço do mercado salvo."
    if rota == "/aprovar":
        banco.aprovar(db, pid, fornecedores.dinheiro(d.get("preco")), d.get("titulo", ""), d.get("texto", ""))
        return "/", "Anúncio aprovado."
    if rota == "/venda":
        preco = fornecedores.dinheiro(d.get("preco")) or banco.produto(db, pid)["preco"] or 0
        banco.nova_venda(db, pid, int(d.get("quantidade") or 1), preco, d.get("pedido", ""))
        return "/vendas", "Venda registrada."
    if rota == "/avancar":
        banco.avancar(db, pid, d.get("codigo", ""))
        return "/vendas", "Venda atualizada."
    if rota == "/cancelar":
        banco.cancelar(db, pid)
        return "/vendas", "Venda cancelada aqui. Cancele também no Mercado Livre."
    if rota == "/ajustes":
        banco.salvar_config(db, {k: float(d[k]) for k in banco.PADRAO if d.get(k)})
        return "/ajustes", "Ajustes salvos."
    if rota == "/importar":
        nome, texto = d.get("fornecedor", "").strip().lower(), d.get("arquivo", "")
        if not nome:
            raise ValueError("Informe o fornecedor")
        ler = fornecedores.ler_woocommerce if texto.lstrip().startswith("[") else fornecedores.ler_csv
        lista = ler(texto, nome)
        banco.salvar_produtos(db, lista)
        return "/", f"{len(lista)} produtos importados."
    raise ValueError("Ação desconhecida")


class Painel(BaseHTTPRequestHandler):
    def responder(self, codigo, corpo="", destino=None):
        dados = corpo.encode()
        self.send_response(codigo)
        if destino:
            self.send_header("Location", destino)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(dados)))
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()
        self.wfile.write(dados)

    def local(self):
        return self.headers.get("Host") in (f"localhost:{PORTA}", f"127.0.0.1:{PORTA}")

    def do_GET(self):
        u = urllib.parse.urlsplit(self.path)
        if not self.local() or u.path not in TELAS:
            return self.responder(404, "Não encontrado")
        q, db = dict(urllib.parse.parse_qsl(u.query)), banco.abrir()
        try:
            aba = "/" if u.path == "/anuncio" else u.path
            self.responder(200, pagina(aba, TELAS[u.path](db, q), q.get("ok", ""), q.get("erro", "")))
        except ValueError as x:
            self.responder(400, pagina("/", "", erro=str(x)))
        finally:
            db.close()

    def do_POST(self):
        tamanho = int(self.headers.get("Content-Length") or 0)
        if not self.local() or tamanho > LIMITE:
            return self.responder(403, "Recusado")
        bruto = b"Content-Type: " + self.headers.get("Content-Type", "").encode() + b"\r\n\r\n" + self.rfile.read(tamanho)
        d = {}
        for parte in message_from_bytes(bruto, policy=default).iter_parts():
            conteudo = parte.get_payload(decode=True) or b""
            try:
                d[parte.get_param("name", header="content-disposition")] = conteudo.decode("utf-8")
            except UnicodeDecodeError:
                d[parte.get_param("name", header="content-disposition")] = conteudo.decode("cp1252", "replace")
        if not secrets.compare_digest(d.get("chave", "").encode(), CHAVE.encode()):
            return self.responder(403, "Página antiga. Volte ao painel e recarregue.")
        db, rota = banco.abrir(), urllib.parse.urlsplit(self.path).path
        try:
            destino, msg = executar(db, rota, d)
            self.responder(303, destino=f"{destino}?" + urllib.parse.urlencode({"ok": msg}))
        except (ValueError, KeyError) as x:
            volta = {"/aprovar": f"/anuncio?id={int(d['id'])}&" if d.get("id", "").isdigit() else "/?", "/importar": "/catalogo?",
                     "/ajustes": "/ajustes?", "/mercado": "/?"}.get(rota, "/vendas?")
            self.responder(303, destino=volta + urllib.parse.urlencode({"erro": str(x)}))
        finally:
            db.close()

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print(f"Painel aberto em http://localhost:{PORTA}  (Ctrl+C para parar)")
    ThreadingHTTPServer(("127.0.0.1", PORTA), Painel).serve_forever()
