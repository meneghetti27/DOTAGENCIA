"""Opção 3 — estilo da ref "Workation / Business & Coffee" (merch de clube vintage): script elegante, subtítulo script
com '&', desenho de linha do prédio (feito à mão em SVG, inspirado na foto do Colégio Mãe de Deus), linha em caixa alta,
assinatura script e linha final pequena. 1 cor sobre moletom preto. -> opcao3/costas-<cor>.png, peito-<cor>.png"""
import subprocess, sys
from pathlib import Path
A = Path(__file__).parent.resolve(); OUT = A / "opcao3"; OUT.mkdir(exist_ok=True)
F = {"nor": "script/norican.woff2", "gh": "script/grand-hotel.woff2", "mono": "space-mono-700.woff2", "yt": "script/yellowtail.woff2"}
def predio(c, w=3, bg="#0A0A0C"):
    """prédio em linha: 3 blocos escalonados (como na foto), janelas em faixas, árvores e tabela de basquete"""
    L = []
    def r(x, y, ww, hh, extra=""): L.append(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" {extra}/>')
    def l(x1, y1, x2, y2): L.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
    # bloco da esquerda (baixo)
    r(60, 150, 170, 150)
    for fy in (175, 215, 255):
        for fx in range(75, 220, 28): r(fx, fy, 18, 22)
    # torre da escada
    r(230, 110, 50, 190); [l(230, y, 280, y) for y in range(130, 300, 22)]
    # bloco do meio
    r(280, 90, 210, 210); l(280, 100, 490, 100)
    for fy in (120, 165, 210):
        for fx in range(295, 480, 30): r(fx, fy, 20, 28)
    # bloco da direita (alto)
    r(490, 40, 250, 260); l(490, 52, 740, 52); r(470, 28, 70, 12)
    for fy in (75, 125, 175, 225):
        r(510, fy, 30, 34); [r(fx, fy + 4, 26, 26) for fx in range(600, 730, 34)]
    l(560, 60, 560, 300); l(575, 60, 575, 300)
    # térreo: marquise e colunas
    l(40, 268, 470, 268); [l(x, 268, x, 300) for x in range(70, 470, 50)]
    # chão
    l(0, 300, 800, 300); l(20, 312, 780, 312)
    # árvores (copas em curvas)
    def arvore(cx, base, s):
        L.append(f'<path d="M{cx} {base} L{cx} {base-60*s} M{cx} {base-40*s} L{cx-18*s} {base-62*s} M{cx} {base-48*s} L{cx+16*s} {base-70*s}"/>')
        L.append(f'<path fill="{bg}" d="M{cx-55*s} {base-70*s} q-10 -40 30 -55 q10 -35 50 -25 q40 -15 55 25 q35 15 15 50 q5 30 -40 30 q-30 15 -60 0 q-45 5 -50 -25z"/>')
    arvore(40, 300, 1.25); arvore(380, 300, .9); arvore(740, 300, 1.15)
    # tabela de basquete
    l(790, 300, 790, 150); r(760, 120, 60, 40); r(778, 138, 24, 16); L.append('<ellipse cx="790" cy="162" rx="14" ry="4"/>')
    return f'<g fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round">{"".join(L)}</g>'
def html(cor, peito=False, fundo="#0A0A0C"):
    ff = "".join(f"@font-face{{font-family:{k};src:url('file://{A/'fontes'/v}')}}" for k, v in F.items())
    s = .32 if peito else 1
    corpo = f'''
<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) scale({s});width:1300px;text-align:center;color:{cor}">
  <div style="font-family:nor;font-size:300px;line-height:.9;margin-bottom:-30px;transform:rotate(-4deg);position:relative;left:-60px">Terceirão</div>
  <div style="position:relative;height:430px;margin-top:10px">
    <div style="position:absolute;left:330px;top:-10px;font-family:gh;font-size:120px;white-space:nowrap">Turma <span style="font-family:yt;font-size:130px">&amp;</span> 2027</div>
    <svg viewBox="-90 -20 990 345" style="position:absolute;left:150px;top:105px;width:1000px">{predio(cor, 3.2, fundo if fundo != "transparent" else "#0A0A0C")}</svg>
  </div>
  <div style="font-family:mono;font-size:40px;letter-spacing:.14em;margin-top:30px">COLÉGIO MÃE DE DEUS · ENSINO MÉDIO</div>
  <div style="font-family:nor;font-size:118px;line-height:1.1;margin-top:4px">Os Formandos</div>
  <div style="font-family:mono;font-size:36px;letter-spacing:.2em;margin-top:6px">3º ANO · EST. 2027</div>
</div>'''
    return f"<!doctype html><html><head><meta charset=utf-8><style>{ff}body{{margin:0;width:1500px;height:1800px;overflow:hidden;background:{fundo}}}</style></head><body>{corpo}</body></html>"
def png(nome, h, transp=False):
    p = OUT / f"_{nome}.html"; p.write_text(h)
    subprocess.run(["node", str(A.parent / "tools/html-to-png-exato.js"), str(p), str(OUT / f"{nome}.png"), "1500", "1800", "1", "t" if transp else ""], check=True); p.unlink()
if __name__ == "__main__":
    for nome, cor in [("roxo", "#996BB3"), ("lilas", "#E4CFF7")]:
        png(f"costas-{nome}", html(cor)); png(f"costas-{nome}-transparente", html(cor, fundo="transparent"), True)
        png(f"peito-{nome}", html(cor, True))
