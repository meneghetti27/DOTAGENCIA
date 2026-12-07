"""Bolha retrô: 50 opções de '27' pequeno embaixo do TER CEI RÃO (costas). Estilos no mesmo acabamento do logo (bolha 3D lilás/roxo)."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from opcao2_motor import html, ln, render, camadas_3d, camadas_eco, camadas_listras, L, R, U, P, B
AQ = Path(__file__).parent.resolve(); OUT = AQ / "previas/bolha"; OUT.mkdir(parents=True, exist_ok=True); A0 = AQ.parent
FT = ["masa", "cherry", "shrik", "bagel", "chubby"]
ST = [lambda: camadas_3d(fill=L, dk=U, fora=R, n=40), lambda: camadas_3d(fill=B, dk=U, fora=R, n=40), lambda: camadas_3d(fill=R, dk=U, fora=L, n=40),
      lambda: camadas_3d(fill=L, dk=U, n=30, sw=14), lambda: camadas_eco(fill=L, cores=(U, R))]
TXT = ["27", "’27"]
nums = []
for fi, f in enumerate(FT):
    for si, s in enumerate(ST):
        for ti, t in enumerate(TXT):
            n = f"n{fi}{si}{ti}"; nums.append(n)
render([(n, html([ln(TXT[int(n[3])], 400, eq=False)], ST[int(n[2])](), FT[int(n[1])], -6, fundo=False)) for n in nums], OUT / "_n")
logo = Image.open(A0 / "opcao2/logo/separados/logo-20-transparente.png").convert("RGBA"); logo = logo.crop(logo.getbbox())
POS = [(.30, 0, -.10), (.26, .18, -.12), (.34, 0, -.18), (.24, -.18, -.08), (.30, .26, -.20)]
for k, n in enumerate(nums):
    num = Image.open(OUT / "_n" / f"{n}.png").convert("RGBA"); num = num.crop(num.getbbox())
    esc, dx, dy = POS[(k // 2) % 5]
    wl = int(logo.width * esc); num = num.resize((wl, int(num.height * wl / num.width)), Image.LANCZOS)
    can = Image.new("RGBA", (logo.width + 400, logo.height + num.height + 50), (0, 0, 0, 0)); can.alpha_composite(logo, (200, 0))
    can.alpha_composite(num, (200 + logo.width // 2 - wl // 2 + int(logo.width * dx), logo.height + int(num.height * dy)))
    can = can.crop(can.getbbox()); bg = Image.new("RGB", (1500, 1800), (10, 10, 12)); kk = min(1050 / can.width, 1350 / can.height)
    can = can.resize((int(can.width * kk), int(can.height * kk)), Image.LANCZOS); bg.paste(can, ((1500 - can.width) // 2, (1800 - can.height) // 2), can)
    bg.save(OUT / f"B{k+1:02d}.png")
ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
for s in (0, 25):
    cv = Image.new("RGB", (5 * 380, 5 * 456), (10, 10, 12))
    for j in range(25):
        im = Image.open(OUT / f"B{s+j+1:02d}.png").convert("RGB").crop((150, 120, 1350, 1680)).resize((380, 494)).crop((0, 0, 380, 456))
        ImageDraw.Draw(im).text((8, 6), f"B{s+j+1:02d}", font=ft, fill="#FFD84D"); cv.paste(im, ((j % 5) * 380, (j // 5) * 456))
    cv.save(OUT.parent / f"bolha-50-{s//25+1}.jpg", quality=90)
print("ok")
