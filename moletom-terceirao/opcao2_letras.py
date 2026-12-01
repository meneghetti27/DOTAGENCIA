"""Opção 2 do moletom: mesma escrita (TER/CEI/RÃO + 27) e mesmas cores, letra GROOVY/retrô (refs do dono).
-> opcao2/letras/<n>-<fonte>.png + todas.jpg"""
import costas
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
AQUI = Path(__file__).parent; OUT = AQUI / "opcao2/letras"; OUT.mkdir(parents=True, exist_ok=True)
costas.FD = (AQUI / "fontes/groovy").resolve().as_uri()
costas.LINHAS = [("TER", 0, 0), ("CEI", 0, 0), ("RÃO", 0, 0)]
FONTES = ["g_shrikhand.ttf", "g_cherry-bomb-one.ttf", "chubby_and_groovy.ttf", "groovy_clouds.otf", "groovy_orange.otf", "groovy_vibes.otf",
          "hippie_mods.otf", "hippie_vintage.otf", "masa_groovy.ttf", "retro_cool.otf", "retro_groovy.ttf", "retrovibes.ttf"]
if __name__ == "__main__":
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    pngs = []
    for i, f in enumerate(FONTES, 1):
        costas.ANO_FONTE = f
        costas.ANO_INT = dict(txt="27", fam="A", tam=230, ax=.72, ay=0, rot=-6, cor="branco", esc_dy=25)
        html = costas.html(f, True, False).replace("</style>", ".esc{display:none!important}</style>", 1).replace(".ln span{position:absolute;left:-.5em;top:0;padding:0 .5em;", ".ln span{position:absolute;left:-.5em;top:-.35em;padding:.35em .5em 0;")
        h = OUT / f"_{i}.html"; h.write_text(html)
        png = OUT / f"{i:02d}-{f.split('.')[0]}.png"; costas.render(h, png); h.unlink(); pngs.append(png); print("ok", f)
    c = Image.new("RGB", (6 * 375, 2 * 450), "#0A0A0C")
    for k, p in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((375, 450)); ImageDraw.Draw(im).text((10, 6), f"{k+1:02d}", font=ft, fill="#FFD84D")
        c.paste(im, ((k % 6) * 375, (k // 6) * 450))
    c.save(OUT / "todas.jpg", quality=88)
