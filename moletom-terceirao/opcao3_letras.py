"""Opção 3 — 30 letras diferentes no mesmo layout (costas J01). -> opcao3/letras/L01..L30 + folhas"""
import subprocess, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import opcao3_30 as o
A = o.A; OUT = A / "opcao3/letras"; OUT.mkdir(parents=True, exist_ok=True)
FS = ["norican", "yesteryear", "satisfy", "rochester", "playball", "sail", "yellowtail", "damion", "cookie", "grand-hotel",
      "mr-dafoe", "kaushan-script", "lobster", "lobster-two", "pacifico", "leckerli-one", "sofia", "courgette", "oleo-script",
      "lily-script-one", "berkshire-swash", "great-vibes", "alex-brush", "niconne", "clicker-script", "marck-script",
      "condiment", "dancing-script", "parisienne", "seaweed-script"]
v = o.V[0]
for i, f in enumerate(FS, 1):
    h = o.costas(v, "#E4CFF7").replace("script/norican.woff2", f"script/{f}.woff2")
    p = OUT / "_t.html"; p.write_text(h)
    subprocess.run(["node", str(A.parent / "tools/html-to-png-exato.js"), str(p), str(OUT / f"L{i:02d}-{f}.png"), "1500", "1800"], check=True)
p.unlink()
ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
for s in range(0, 30, 15):
    cv = Image.new("RGB", (2500, 1500), "#0A0A0C")
    for j, f in enumerate(FS[s:s+15]):
        im = Image.open(OUT / f"L{s+j+1:02d}-{f}.png").convert("RGB").crop((100, 250, 1400, 1550)).resize((500, 500))
        ImageDraw.Draw(im).text((8, 6), f"{s+j+1:02d} {f}", font=ft, fill="#FFD84D"); cv.paste(im, ((j % 5) * 500, (j // 5) * 500))
    cv.save(OUT / f"letras-{s//15+1}.jpg", quality=90)
