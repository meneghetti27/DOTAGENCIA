"""Favoritos do logo da opção 2 com "2027" pequeno embaixo, no mesmo estilo (mesma fonte, cor, borda e sombra 3D).
-> opcao2/logo/com-ano/<nn>.png (+ -transparente) + todas.jpg"""
import opcao2_letra as ol, opcao2_logo as lg
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
OUT = Path(__file__).parent / "opcao2/logo/com-ano"; OUT.mkdir(parents=True, exist_ok=True); ol.OUT = OUT
FAV = ["02", "04", "07", "09", "17", "20"]
def palavra(w, ano_px, ano="2027"):
    return ('<div style="display:grid;justify-items:center">'
            '<div class=l style="font-size:400px">TER</div><div class=l style="font-size:400px">CEI</div>'
            '<div class=l style="font-size:400px;margin-top:.0em;position:relative;left:.06em">RÃO</div>'
            f'<div class="m" style="font-size:200px;margin-top:.25em;left:.7em">{ano}</div></div>')
ol.oc.palavra = palavra
if __name__ == "__main__":
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40); pngs = []
    for n in FAV:
        v = lg.V[int(n) - 1]
        fill, dk, nn, (dx, dy), sw, sk, lh, ext = v
        k = .5
        sh = ",".join(f"{dx*i:.1f}px {dy*i:.1f}px 0 {dk}" for i in range(1, int(nn * k) + 1))
        extra = lg.css(v) + (f" @font-face{{{{font-family:N;src:url('{ol.oc.FG}/g_cherry-bomb-one.ttf')}}}} .m{{{{font-family:N;line-height:.84;white-space:nowrap;text-align:center;position:relative;z-index:5;"
                              f"color:{fill};-webkit-text-stroke:{sw*k*1.4:.0f}px {dk};paint-order:stroke fill;text-shadow:{sh}}}}}")
        ol.oc.BASE = lg.base.replace("</style>", extra + "</style>")
        ol.um(lg.F, n, True); ol.um(lg.F, n + "-transparente", False); pngs.append(OUT / f"{n}.png")
    c = Image.new("RGB", (3 * 600, 2 * 720), "#0A0A0C")
    for k, p in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((600, 720)); ImageDraw.Draw(im).text((14, 10), FAV[k], font=ft, fill="#FFD84D")
        c.paste(im, ((k % 3) * 600, (k // 3) * 720))
    c.save(OUT / "todas.jpg", quality=90)
