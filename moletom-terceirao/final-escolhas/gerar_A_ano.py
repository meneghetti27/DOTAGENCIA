"""Combinação A: 30 posições do 2027 (menor) nas costas. -> final-escolhas/ano-A/P01..P30 + folhas"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
import copy
import opcao2_wavy as w, opcao2_wavy_e as e
from opcao2_motor import render, L
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
OUT = Path(__file__).parent.resolve() / "ano-A"; OUT.mkdir(exist_ok=True)
l, f, o = w.V[30]
base = e.esc(0, "2027", 100, arcos=(0, 0, 0), gap_y=300, ano_dx=0, ano_arco=0)
base[1]["px"] = 420; base[1]["y"] += 25; base[2]["y"] += 20
o = dict(o); o["giro"] = 0
src = open(Path(__file__).parents[1] / 'opcao2_gscript.py').read(); a = src.index("    filtro = (")
filtro = eval(src[a + len("    filtro = "):src.index("\n    js = (", a)].strip(), {"seed": 7})
# (x, y, px, arco)  — referência: Ter y≈0, cei y≈325, rão y≈620, largura das palavras ~±300
P = [(0, 760, 100, 0), (0, 740, 80, 0), (0, 780, 120, 0), (180, 750, 90, 0), (-180, 750, 90, 0),
     (230, 745, 80, -.1), (-230, 745, 80, .1), (0, 760, 100, -.15), (0, 760, 100, .15), (0, -230, 90, 0),
     (-200, -210, 80, 0), (200, -210, 80, 0), (0, -250, 110, .12), (390, 0, 90, 0), (390, 325, 90, 0),
     (390, 620, 90, 0), (-390, 0, 90, 0), (-390, 325, 90, 0), (-390, 620, 90, 0), (330, 150, 70, 0),
     (-330, 470, 70, 0), (300, 690, 80, 0), (-300, 690, 80, 0), (0, 160, 70, 0), (0, 470, 70, 0),
     (260, -170, 80, -.1), (-260, 800, 80, .1), (0, 840, 140, 0), (0, 720, 60, 0), (0, 900, 100, 0)]
lista = []
for i, (x, y, px, arco) in enumerate(P, 1):
    ls = copy.deepcopy(base); ls[-1].update(x=x, y=y, px=px, arco=arco)
    h = w.svg(ls, f, **o)
    k = h.rindex("2027</textPath>"); j = h.rindex('<text style="', 0, k)
    h = h[:j] + h[j:k].replace('<text style="', '<text fill="' + L + '" style="', 1) + h[k:]
    h = h.replace("<defs>", "<defs>" + filtro).replace("<g id=g>", "<g filter='url(#imp)'><g id=g>").replace("</svg><script>", "</g></svg><script>")
    lista.append((f"P{i:02d}", h))
render(lista, OUT)
ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
for s in (0, 15):
    cv = Image.new("RGB", (2500, 1500), "#0A0A0C")
    for j in range(15):
        n = f"P{s+j+1:02d}"; im = Image.open(OUT / f"{n}.png").convert("RGB").crop((150, 150, 1350, 1650)).resize((400, 500))
        ImageDraw.Draw(im).text((8, 6), n, font=ft, fill="#FFD84D"); cv.paste(im, ((j % 5) * 500 + 50, (j // 5) * 500))
    cv.save(OUT / f"posicoes-{s//15+1}.jpg", quality=90)
