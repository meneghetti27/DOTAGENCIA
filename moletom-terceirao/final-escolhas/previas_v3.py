"""Prévias pedidas (não entram no PDF ainda): groovy 30 versões de cor/espessura, bolha 10 versões do 27, merch vintage novo."""
import sys, re, copy; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from opcao2_motor import render
import opcao2_wavy as w, opcao2_wavy_e as e
AQ = Path(__file__).parent.resolve(); OUT = AQ / "previas"; A0 = AQ.parent
src = open(A0 / 'opcao2_gscript.py').read(); a = src.index("    filtro = (")
filtro = eval(src[a + len("    filtro = "):src.index("\n    js = (", a)].strip(), {"seed": 7})
L, LL, R, U, B = "#E4CFF7", "#D2B8EC", "#996BB3", "#3E2353", "#FFFFFF"
def groovy(fill, borda, sombra, afina, cor_afina, ano_fill):
    l, f, o = w.V[30]
    ls = e.esc(0, "2027", 100, arcos=(0, 0, 0), gap_y=300, ano_dx=0, ano_arco=0)
    ls[1]["px"] = 420; ls[1]["y"] += 25; ls[2]["y"] += 20; ls[-1].update(x=0, y=760, px=100, arco=-.15)
    o = dict(o); o.update(giro=0, fill=fill, sombra=sombra, gap=(borda, 12))
    h = w.svg(ls, f, **o)
    i0 = h.index(f'<g fill="{fill}">'); i1 = h.index("</g>", i0)
    g = h[i0:i1]
    if afina: g = g.replace(f'<g fill="{fill}">', f'<g fill="{fill}" stroke="{cor_afina}" stroke-width="{afina}" stroke-linejoin="round">')
    k = g.rindex('<text style="'); g = g[:k] + g[k:].replace('<text style="', f'<text fill="{ano_fill}" stroke-width="{min(afina,6)}" style="', 1)
    h = h[:i0] + g + h[i1:]
    return h.replace("<defs>", "<defs>" + filtro).replace("<g id=g>", "<g filter='url(#imp)'><g id=g>").replace("</svg><script>", "</g></svg><script>")
# (recheio, borda externa, sombra 3D, afinar px, cor do afinar)
CORES = [(L, B, U), (LL, B, U), (L, B, R), (LL, B, R), (L, R, U), (L, B, "#2E1A3D")]
AF = [(0, None), (10, B), (16, B), (12, R), (10, U)]
V = [(f, b, s, af, ca or b) for (f, b, s) in CORES for (af, ca) in AF]
lista = [(f"G{i+1:02d}", groovy(f, b, s, af, ca, f)) for i, (f, b, s, af, ca) in enumerate(V)]
# merch vintage: costas Terceirão reto na Satisfy + 2027 + só o capelo; frente: logo redondo sem "TURMA 2027"
import opcao3_30 as o3, opcao3_capelo as cap
FFc = f"@font-face{{font-family:S;src:url('file://{A0}/fontes/script/satisfy.woff2')}}"
hC = (f"<!doctype html><html><head><meta charset=utf-8><style>{FFc}body{{margin:0;width:1500px;height:1800px;background:radial-gradient(ellipse 60% 45% at 50% 45%,#1E1229 0%,#0A0A0C 72%);color:{L}}}"
      f"#b{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);text-align:center;width:1300px}}"
      f".t{{font-family:S;font-size:290px;line-height:1;-webkit-text-stroke:12px {L}}} .y{{font-family:S;font-size:190px;line-height:1;-webkit-text-stroke:8px {L}}}</style></head>"
      f"<body><div id=b><div class=t>Terceirão</div><div class=y>2027</div><div style='margin-top:40px'>{cap.capelo(L, '#0A0A0C')}</div></div></body></html>")
hF = o3.frente(0, L).replace("script/norican.woff2", "script/satisfy.woff2")
hF = re.sub(r'<text x="300" y="392"[^>]*>TURMA 2027</text>', '', hF).replace('y="335" text-anchor="middle" font-family="S"', 'y="365" text-anchor="middle" font-family="S"')
lista += [("C-costas", hC), ("C-frente", hF)]
render(lista, OUT)
# bolha: 10 versões do 27 embaixo
logo = Image.open(A0 / "opcao2/logo/separados/logo-20-transparente.png").convert("RGBA"); logo = logo.crop(logo.getbbox())
S27 = {k: Image.open(A0 / f"final/simbolo/simbolo-27-{k}.png").convert("RGBA") for k in ("roxo", "branco")}
BV = [("roxo", .30, 0, -.18, 0), ("roxo", .22, 0, -.10, 0), ("roxo", .30, .22, -.20, -8), ("roxo", .30, -.22, -.20, 8), ("branco", .30, 0, -.18, 0),
      ("branco", .24, .25, -.15, -10), ("roxo", .38, 0, -.25, -6), ("roxo", .18, .30, -.08, 0), ("branco", .38, 0, -.25, 6), ("roxo", .26, -.28, -.12, -12)]
for i, (k, esc, dx, dy, rot) in enumerate(BV, 1):
    n = S27[k].crop(S27[k].getbbox()); wl = int(logo.width * esc); n = n.resize((wl, int(n.height * wl / n.width)), Image.LANCZOS).rotate(rot, Image.BICUBIC, expand=True)
    can = Image.new("RGBA", (logo.width + 400, logo.height + n.height + 100), (0, 0, 0, 0)); can.alpha_composite(logo, (200, 0))
    can.alpha_composite(n, (200 + logo.width // 2 - n.width // 2 + int(logo.width * dx), logo.height + int(n.height * dy)))
    can = can.crop(can.getbbox()); bg = Image.open(AQ / "C-costas-20.png").convert("RGB").copy()
    bg = Image.new("RGB", (1500, 1800), (10, 10, 12)); kk = min(1100 / can.width, 1400 / can.height); can = can.resize((int(can.width * kk), int(can.height * kk)), Image.LANCZOS)
    bg.paste(can, ((1500 - can.width) // 2, (1800 - can.height) // 2), can); bg.save(OUT / f"B{i:02d}.png")
def folha(pref, n, cols, nome):
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28); rows = (n + cols - 1) // cols
    cv = Image.new("RGB", (cols * 360, rows * 432), (10, 10, 12))
    for j in range(n):
        im = Image.open(OUT / f"{pref}{j+1:02d}.png").convert("RGB").crop((150, 220, 1350, 1660)).resize((360, 432)); ImageDraw.Draw(im).text((8, 6), f"{pref}{j+1:02d}", font=ft, fill="#FFD84D"); cv.paste(im, ((j % cols) * 360, (j // cols) * 432))
    cv.save(OUT / nome, quality=90)
folha("G", 30, 6, "groovy-30.jpg"); folha("B", 10, 5, "bolha-27-10.jpg")
cv = Image.new("RGB", (1500, 900), (10, 10, 12))
for j, n in enumerate(["C-costas", "C-frente"]): cv.paste(Image.open(OUT / f"{n}.png").convert("RGB").resize((750, 900)), (j * 750, 0))
cv.save(OUT / "merch-vintage.jpg", quality=90); print("ok")
