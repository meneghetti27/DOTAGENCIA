import os
import sqlite3

import anuncio
import taxas

PADRAO = dict(margem=20.0, comissao=12.0, imposto=6.0, estoque_min=5)
# Taxa cobrada em cima do custo para despachar como dropshipping.
TAXA_FORNECEDOR = {"calcados": 10}
# Fluxo da venda. Só anda uma etapa por vez.
ETAPAS = ["nova", "aprovada", "comprada", "despachada", "entregue"]


def abrir(caminho=None):
    caminho = caminho or os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados", "sistema.db")
    if caminho != ":memory:":
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
    db = sqlite3.connect(caminho)
    db.row_factory = sqlite3.Row
    db.executescript("""
    CREATE TABLE IF NOT EXISTS config(chave TEXT PRIMARY KEY, valor REAL);
    CREATE TABLE IF NOT EXISTS produtos(
      id INTEGER PRIMARY KEY, fornecedor TEXT, codigo TEXT, nome TEXT, descricao TEXT,
      custo INTEGER, estoque INTEGER, peso REAL, imagem TEXT, link TEXT,
      preco_mercado INTEGER, aprovado INTEGER DEFAULT 0, titulo TEXT, texto TEXT, preco INTEGER,
      atualizado TEXT DEFAULT CURRENT_TIMESTAMP, UNIQUE(fornecedor, codigo));
    CREATE TABLE IF NOT EXISTS vendas(
      id INTEGER PRIMARY KEY, produto_id INTEGER REFERENCES produtos(id), quantidade INTEGER,
      preco INTEGER, pedido_ml TEXT UNIQUE, etapa TEXT DEFAULT 'nova', lucro INTEGER,
      pedido_fornecedor TEXT, criada TEXT DEFAULT CURRENT_TIMESTAMP);
    """)
    return db


def config(db):
    return {**PADRAO, **{l["chave"]: l["valor"] for l in db.execute("SELECT * FROM config")}}


def salvar_config(db, novos):
    for k, v in novos.items():
        if k not in PADRAO or not 0 <= v < 1000:
            raise ValueError(f"Valor inválido em {k}")
    c = {**config(db), **novos}
    if c["margem"] + c["comissao"] + c["imposto"] >= 95:
        raise ValueError("Margem + comissão + imposto precisa ficar abaixo de 95%")
    db.executemany("INSERT OR REPLACE INTO config VALUES(?,?)", novos.items())
    db.commit()


def salvar_produtos(db, lista):
    for p in lista:
        db.execute("""INSERT INTO produtos(fornecedor,codigo,nome,descricao,custo,estoque,peso,imagem,link)
          VALUES(:fornecedor,:codigo,:nome,:descricao,:custo,:estoque,:peso,:imagem,:link)
          ON CONFLICT(fornecedor,codigo) DO UPDATE SET nome=excluded.nome,descricao=excluded.descricao,
          custo=excluded.custo,estoque=excluded.estoque,peso=excluded.peso,imagem=excluded.imagem,
          link=excluded.link,atualizado=CURRENT_TIMESTAMP""", p)
    db.commit()


def custo_total(p):
    taxa = TAXA_FORNECEDOR.get(p["fornecedor"], 0)
    return -(-p["custo"] * (100 + taxa) // 100)


def analisar(p, cfg):
    """Situação do produto: preço mínimo, conta completa e veredito."""
    p = dict(p)
    p["risco"] = anuncio.risco(p["nome"])
    p["minimo"] = taxas.preco_minimo(custo_total(p), p["peso"], cfg)
    p["conta"] = p["minimo"] and taxas.resultado(p["minimo"], custo_total(p), p["peso"], cfg)
    alerta = ""
    if p["aprovado"]:
        r = taxas.resultado(p["preco"], custo_total(p), p["peso"], cfg)
        if r is None or r["margem"] < cfg["margem"]:
            alerta = "margem caiu: reajustar o preço"
        elif p["estoque"] < cfg["estoque_min"]:
            alerta = "estoque baixo: pausar"
        p["conta"] = r
    p["alerta"] = alerta
    if p["minimo"] is None:
        p["status"] = "sem_conta"
    elif p["estoque"] < cfg["estoque_min"]:
        p["status"] = "pouco_estoque"
    elif p["risco"]:
        p["status"] = "risco"
    elif not p["preco_mercado"]:
        p["status"] = "falta_mercado"
    else:
        p["status"] = "bom" if p["minimo"] <= p["preco_mercado"] else "caro"
    return p


def produto(db, pid):
    p = db.execute("SELECT * FROM produtos WHERE id=?", (pid,)).fetchone()
    if not p:
        raise ValueError("Produto não encontrado")
    return p


def aprovar(db, pid, preco, titulo, texto):
    cfg, p = config(db), produto(db, pid)
    r = taxas.resultado(preco, custo_total(p), p["peso"], cfg) if preco > 0 else None
    if r is None or r["margem"] < cfg["margem"]:
        raise ValueError(f"Esse preço não dá {cfg['margem']:g}% de margem")
    if p["estoque"] < cfg["estoque_min"]:
        raise ValueError("Estoque do fornecedor abaixo do mínimo")
    titulo = titulo.strip()
    if not titulo or len(titulo) > 60:
        raise ValueError("O título precisa ter de 1 a 60 caracteres")
    db.execute("UPDATE produtos SET aprovado=1,preco=?,titulo=?,texto=? WHERE id=?",
               (preco, titulo, texto, pid))
    db.commit()


def nova_venda(db, pid, quantidade, preco, pedido_ml):
    produto(db, pid)
    if quantidade < 1 or preco < 100 or not pedido_ml.strip():
        raise ValueError("Preencha pedido, quantidade e preço")
    try:
        # pedido_ml é único: a mesma venda nunca gera duas compras
        db.execute("INSERT INTO vendas(produto_id,quantidade,preco,pedido_ml) VALUES(?,?,?,?)",
                   (pid, quantidade, preco, pedido_ml.strip()))
    except sqlite3.IntegrityError:
        raise ValueError("Esse pedido já foi registrado") from None
    db.commit()


def lucro_venda(db, venda):
    """Lucro com o custo de agora. O frete é estimado sobre o peso total do pacote."""
    p, q = produto(db, venda["produto_id"]), venda["quantidade"]
    um = taxas.resultado(venda["preco"], custo_total(p), p["peso"], config(db))
    pacote = taxas.frete(venda["preco"], p["peso"] * q)
    if um is None or pacote is None:
        return None
    return (um["lucro"] + um["frete"]) * q - pacote


def avancar(db, vid, pedido_fornecedor="", aceitar_prejuizo=False):
    v = db.execute("SELECT * FROM vendas WHERE id=?", (vid,)).fetchone()
    if not v or v["etapa"] not in ETAPAS[:-1]:
        raise ValueError("Venda não encontrada ou já finalizada")
    lucro, codigo = v["lucro"], v["pedido_fornecedor"]
    if v["etapa"] == "nova":
        p, lucro = produto(db, v["produto_id"]), lucro_venda(db, v)
        if p["estoque"] < v["quantidade"]:
            raise ValueError("Fornecedor sem estoque suficiente: procure outro ou cancele a venda")
        if (lucro is None or lucro <= 0) and not aceitar_prejuizo:
            raise ValueError("Essa compra daria prejuízo com o custo atual do fornecedor")
    if v["etapa"] == "aprovada":
        codigo = pedido_fornecedor.strip()
        if not codigo:
            raise ValueError("Informe o número do pedido no fornecedor")
    proxima = ETAPAS[ETAPAS.index(v["etapa"]) + 1]
    db.execute("UPDATE vendas SET etapa=?,lucro=?,pedido_fornecedor=? WHERE id=? AND etapa=?",
               (proxima, lucro, codigo, vid, v["etapa"]))
    db.commit()


def cancelar(db, vid):
    n = db.execute("UPDATE vendas SET etapa='cancelada',lucro=0 WHERE id=? AND etapa IN('nova','aprovada')",
                   (vid,)).rowcount
    db.commit()
    if not n:
        raise ValueError("Já foi comprada no fornecedor: resolva com ele antes")
