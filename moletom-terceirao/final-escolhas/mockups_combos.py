"""Aplica as 3 combinações (A, B, C) nas fotos reais de mockup: moletom frente+costas, camiseta e boné.
-> final-escolhas/aplicacoes/<combo>-moletom.png, -costas-close.png, -camiseta.png, -bone.png"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from pathlib import Path
from PIL import Image, ImageFilter
from mockup_foto import estampa, FOTO
AQ = Path(__file__).parent; T = AQ / "transparentes"; OUT = AQ / "aplicacoes"; OUT.mkdir(exist_ok=True)
R = AQ.parent / "referencias/mockups"
def base(p, k):
    im = Image.open(p).convert("RGB")
    return im.resize((im.width * k, im.height * k), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 55, 2)).convert("RGBA")
for c in "ABC":
    costas = Image.open(T / f"{c}-costas.png").convert("RGBA"); frente = Image.open(T / f"{c}-frente.png").convert("RGBA")
    asp = (lambda a: a.getbbox()[3] - a.getbbox()[1]) (costas) / ((lambda a: a.getbbox()[2] - a.getbbox()[0])(costas))
    K = 4; b = base(FOTO, K)
    lc = int((118 if asp < 1.3 else 92) * K)       # arte alta fica mais estreita pra caber nas costas
    estampa(b, costas, cx=467 * K, cy=(178 if asp < 1.3 else 185) * K, larg=lc, desloc=0.6 * K)
    estampa(b, frente, cx=224 * K, cy=120 * K, larg=34 * K, desloc=2)
    b.convert("RGB").save(OUT / f"{c}-moletom.png")
    b.crop((330 * K, 20 * K, 610 * K, 340 * K)).convert("RGB").save(OUT / f"{c}-costas-close.png")
    K = 2; b = base(R / "camiseta-preta.jpg", K)
    estampa(b, costas, cx=670 * K, cy=(360 if asp < 1.3 else 380) * K, larg=(250 if asp < 1.3 else 190) * K, desloc=0.6 * K)
    b.convert("RGB").save(OUT / f"{c}-camiseta.png")
    b = base(R / "bone-preto.jpg", K); estampa(b, frente, cx=688 * K, cy=420 * K, larg=230 * K, desloc=0.5 * K)
    b.convert("RGB").save(OUT / f"{c}-bone.png")
print("ok")
