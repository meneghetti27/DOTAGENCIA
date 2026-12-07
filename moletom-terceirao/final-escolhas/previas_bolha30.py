"""Bolha retrô: 30 variantes da B04 ('27 à direita) com o MESMO acabamento do logo principal (logo 20: recheio lilás, sombra uva longa, borda roxa)."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import opcao2_letra as ol, opcao2_logo as lg
AQ = Path(__file__).parent.resolve(); OUT = AQ / "previas/bolha30"; OUT.mkdir(parents=True, exist_ok=True); A0 = AQ.parent
ol.OUT = OUT
base = lg.V[19]   # (L, U, 100, (1,1.2), 26, -10, -.1, (R,12)) = logo principal
def var(fill=None, n=None, sw=None):
    v = list(base); v[0] = fill or v[0]; v[2] = n or v[2]; v[4] = sw or v[4]; return tuple(v)
NUM = []
for t in ("’27", "27"):
    for fill in (None, "#FFFFFF"):
        for n in (60, 100):
            k = f"{'a' if t.startswith('’') else 'n'}{'w' if fill else 'l'}{n}"
            ol.oc.BASE = lg.base.replace("</style>", lg.css(var(fill, n)) + "</style>")
            ol.oc.palavra = lambda w, a, t=t: f'<div style="display:grid;justify-items:center"><div class=l style="font-size:400px">{t}</div></div>'
            ol.um(lg.F, k, False); NUM.append(k)
logo = Image.open(A0 / "opcao2/logo/separados/logo-20-transparente.png").convert("RGBA"); logo = logo.crop(logo.getbbox())
# B04 = '27 lilás/branco, ~26% da largura, à direita. Variantes: número, recheio, sombra, tamanho e posição
POS = [(.26, .18, -.12), (.24, .22, -.18), (.28, .14, -.08), (.22, .25, -.22), (.30, .10, -.10)]
CMB = [(k, p) for k in ("al100", "al60", "nl100", "nl60", "aw100", "nw100") for p in POS]
ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
for i, (k, (esc, dx, dy)) in enumerate(CMB, 1):
    n = Image.open(OUT / f"{k}.png").convert("RGBA"); n = n.crop(n.getbbox()); wl = int(logo.width * esc); n = n.resize((wl, int(n.height * wl / n.width)), Image.LANCZOS)
    can = Image.new("RGBA", (logo.width + 400, logo.height + n.height + 50), (0, 0, 0, 0)); can.alpha_composite(logo, (200, 0))
    can.alpha_composite(n, (200 + logo.width // 2 - wl // 2 + int(logo.width * dx), logo.height + int(n.height * dy)))
    can = can.crop(can.getbbox()); can.save(OUT / f"B04-{i:02d}-transparente.png")
    bg = Image.new("RGB", (1500, 1800), (10, 10, 12)); kk = min(1050 / can.width, 1350 / can.height); c2 = can.resize((int(can.width * kk), int(can.height * kk)), Image.LANCZOS)
    bg.paste(c2, ((1500 - c2.width) // 2, (1800 - c2.height) // 2), c2); bg.save(OUT / f"B04-{i:02d}.png")
cv = Image.new("RGB", (6 * 330, 5 * 400), (10, 10, 12))
for j in range(30):
    im = Image.open(OUT / f"B04-{j+1:02d}.png").convert("RGB").crop((150, 100, 1350, 1700)).resize((330, 440)).crop((0, 20, 330, 420))
    ImageDraw.Draw(im).text((8, 6), f"{j+1:02d}", font=ft, fill="#FFD84D"); cv.paste(im, ((j % 6) * 330, (j // 6) * 400))
cv.save(AQ / "previas/bolha-B04-30.jpg", quality=90); print("ok")
