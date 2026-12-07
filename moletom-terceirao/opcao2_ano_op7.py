"""Opção 7 da 2ª rodada (2027 inclinado por cima) com outras fontes (dono: '7 mudar fonte'). -> opcao2/logo/ano-op7-fontes/"""
import opcao2_ano_opcoes2 as o2, opcao2_letra as ol, opcao2_logo as lg
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
A = o2.A; OUT = A / "opcao2/logo/ano-op7-fontes"; OUT.mkdir(parents=True, exist_ok=True); ol.OUT = OUT
FS = [("groovy/g_shrikhand.ttf", 240), ("groovy/g_cherry-bomb-one.ttf", 230), ("groovy/groovy_vibes.otf", 260), ("groovy/retro_cool.otf", 240),
      ("sedgwick-ave.ttf", 250), ("rubik-wet-paint.ttf", 220), ("dafont/tagdo.ttf", 250), ("dafont/urban_vibes.ttf", 240)]
if __name__ == "__main__":
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22); pngs = []
    ff = "".join(f"@font-face{{{{font-family:Y{i};src:url('file://{A/'fontes'/f}')}}}}" for i, (f, _) in enumerate(FS))
    ol.oc.BASE = lg.base.replace("</style>", ff + lg.css(o2.V) + "</style>")
    for i, (f, px) in enumerate(FS):
        body = o2.caixa(frente=f'<div style="{o2.AB}left:50%;bottom:-11%;z-index:5;transform:translateX(-40%) rotate(-6deg);font-family:Y{i};font-size:{px}px;color:{o2.fill};-webkit-text-stroke:10px {o2.dk};paint-order:stroke fill;filter:drop-shadow(8px 10px 0 {o2.dk})">2027</div>')
        ol.oc.palavra = lambda w, a, b=body: f'<div style="display:grid;justify-items:center">{b}</div>'
        ol.um(lg.F, f"{i+1:02d}", True); pngs.append((Path(f).stem, OUT / f"{i+1:02d}.png"))
    c = Image.new("RGB", (4 * 450, 2 * 590), "#0A0A0C")
    for k, (t, p) in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((450, 540)); ImageDraw.Draw(im).text((10, 6), f"7.{k+1}", font=ft, fill="#FFD84D")
        c.paste(im, ((k % 4) * 450, (k // 4) * 590)); ImageDraw.Draw(c).text(((k % 4) * 450 + 10, (k // 4) * 590 + 552), t, font=ft, fill="#BBB")
    c.save(OUT / "todas.jpg", quality=88)
