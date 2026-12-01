"""Opção 2 no estilo da ref "Groovy": recheio claro, contorno escuro e sombra 3D longa sólida na diagonal (2 tons do roxo).
-> opcao2/groovy3d/<n>-<fonte>.png (+ -transparente) + todas.jpg"""
import opcao2_letra as ol
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ol.OUT = Path(__file__).parent / "opcao2/groovy3d"; ol.OUT.mkdir(parents=True, exist_ok=True)
FILL, DARK = "#E4CFF7", "#996BB3"
sombra = ",".join(f"{i}px {i}px 0 {DARK}" for i in range(1, 52))
CSS = f".l{{color:{FILL}!important;-webkit-text-stroke:16px {DARK};paint-order:stroke fill;text-shadow:{sombra}}}"
base = ol.oc.BASE
ol.oc.BASE = base.replace("</style>", CSS.replace("{", "{{").replace("}", "}}") + "</style>")
if __name__ == "__main__":
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34); pngs = []
    for i, f in enumerate(ol.FONTES, 1):
        n = f"{i:02d}-{f.split('.')[0]}"; ol.um(f, n, True); ol.um(f, n + "-transparente", False); pngs.append(ol.OUT / f"{n}.png")
    c = Image.new("RGB", (3 * 500, 600), "#0A0A0C")
    for k, p in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((500, 600)); ImageDraw.Draw(im).text((10, 6), f"{k+1:02d}", font=ft, fill="#FFD84D"); c.paste(im, (k * 500, 0))
    c.save(ol.OUT / "todas.jpg", quality=88)
