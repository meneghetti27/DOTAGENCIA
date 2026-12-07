"""Opção 2 (fonte 02 masa_groovy, versão com borda) — 20 variações de logo no estilo da ref "Groovy":
recheio de 1 cor, contorno grosso que abraça letra + sombra, sombra 3D longa e sólida, linhas encaixadas, leve inclinação.
-> opcao2/logo/<nn>.png (+ -transparente) + todas.jpg"""
import opcao2_letra as ol
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
OUT = Path(__file__).parent / "opcao2/logo"; OUT.mkdir(parents=True, exist_ok=True); ol.OUT = OUT
F = "masa_groovy.ttf"
L, R, U, P, B, K = "#E4CFF7", "#996BB3", "#3E2353", "#7A4C99", "#FFFFFF", "#0A0A0C"
# (recheio, cor sombra/contorno, comprimento sombra, direção (dx,dy), contorno px, inclinação deg, entrelinha em, contorno externo extra (cor,px) ou None)
V = [
 (L, R, 50, (1, 1), 16, 0, -.02, None), (L, R, 80, (1, 1), 20, -8, -.06, None), (L, R, 60, (1, 1.4), 18, -6, -.04, None),
 (L, U, 70, (1, 1), 22, -8, -.06, (R, 10)), (B, R, 60, (1, 1), 18, -6, -.04, None), (L, P, 90, (1.2, 1), 22, -10, -.08, None),
 (R, U, 60, (1, 1), 18, -6, -.04, (L, 10)), (L, R, 40, (-1, 1), 16, 6, -.04, None), (B, U, 70, (1, 1), 20, -8, -.06, (R, 12)),
 (L, R, 110, (1, 1), 24, -10, -.1, None), (R, L, 60, (1, 1), 18, -6, -.04, None), (L, P, 50, (0, 1), 18, 0, -.04, None),
 (L, R, 70, (1, .6), 18, -12, -.06, None), (B, R, 90, (1, 1), 24, -8, -.08, (U, 14)), (L, U, 50, (1, 1), 14, -4, -.02, (R, 8)),
 (L, R, 60, (1, 1), 30, -8, -.1, None), (R, U, 90, (1, 1), 22, -10, -.08, (B, 8)), (L, R, 60, (-1, 1.2), 20, 8, -.06, None),
 (B, P, 70, (1, 1), 18, -6, -.06, (L, 10)), (L, U, 100, (1, 1.2), 26, -10, -.1, (R, 12)),
]
def css(v):
    fill, dk, n, (dx, dy), sw, sk, lh, ext = v
    sh = ",".join(f"{dx*i:.1f}px {dy*i:.1f}px 0 {dk}" for i in range(1, n + 1))
    s = f".l{{color:{fill}!important;-webkit-text-stroke:{sw}px {dk};paint-order:stroke fill;text-shadow:{sh}}} .l+.l{{margin-top:{lh}em!important}} #blk{{font-style:normal}} #blk>div{{transform:skewX({sk}deg)}}"
    if ext:
        c, w = ext; s += f" #blk>div{{filter:drop-shadow(0 0 0 {c}) " + " ".join(f"drop-shadow({x}px {y}px 0 {c})" for x, y in [(w,0),(-w,0),(0,w),(0,-w)]) + "}"
    return s.replace("{", "{{").replace("}", "}}")
base = ol.oc.BASE
if __name__ == "__main__":
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34); pngs = []
    for i, v in enumerate(V, 1):
        ol.oc.BASE = base.replace("</style>", css(v) + "</style>")
        n = f"{i:02d}"; ol.um(F, n, True); ol.um(F, n + "-transparente", False); pngs.append(OUT / f"{n}.png")
    c = Image.new("RGB", (5 * 400, 4 * 480), "#0A0A0C")
    for k, p in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((400, 480)); ImageDraw.Draw(im).text((10, 6), f"{k+1:02d}", font=ft, fill="#FFD84D")
        c.paste(im, ((k % 5) * 400, (k // 5) * 480))
    c.save(OUT / "todas.jpg", quality=88)
