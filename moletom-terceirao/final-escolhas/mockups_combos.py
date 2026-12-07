"""Aplica as 3 combinações (A, B, C) nas fotos reais de mockup. -> final-escolhas/aplicacoes/"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from pathlib import Path
from PIL import Image, ImageFilter
from mockup_foto import estampa, FOTO
AQ = Path(__file__).parent; T = AQ / "transparentes"; OUT = AQ / "aplicacoes"; OUT.mkdir(exist_ok=True)
R = AQ.parent / "referencias/mockups"
def base(p, k):
    im = Image.open(p).convert("RGB")
    return im.resize((im.width * k, im.height * k), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 55, 2)).convert("RGBA")
# por combinação: costas (cx, cy, larg) · frente moletom (cx, cy, larg) · camiseta peito (cx, cy, larg) · boné (cx, cy, larg)
CFG = {"A": dict(costas=(467, 182, 74), frente=(180, 124, 108), cam=(790, 262, 120), bone=(688, 375, 300)),
       "B": dict(costas=(467, 175, 96), frente=(215, 120, 34), cam=(690, 300, 290), bone=(688, 375, 280)),
       "C": dict(costas=(467, 178, 118), frente=(205, 120, 34), cam=(790, 262, 110), bone=(688, 340, 220))}
for c, g in CFG.items():
    costas = Image.open(T / f"{c}-costas.png").convert("RGBA"); frente = Image.open(T / f"{c}-frente.png").convert("RGBA")
    K = 4; b = base(FOTO, K)
    x, y, w = g["costas"]; estampa(b, costas, cx=x * K, cy=y * K, larg=w * K, desloc=0.6 * K)
    x, y, w = g["frente"]; estampa(b, frente, cx=x * K, cy=y * K, larg=w * K, desloc=2)
    # cordões do capuz por cima da estampa: devolve os pixels originais da foto nas duas faixas dos cordões
    orig = base(FOTO, K); from PIL import ImageDraw as _D
    m = Image.new("L", b.size, 0); dm = _D.Draw(m)
    for xc in (167.6, 192.4): dm.rounded_rectangle(((xc - 1.5) * K, 76 * K, (xc + 1.5) * K, 158 * K), radius=K, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.2)); b = Image.composite(orig, b, m)
    b.convert("RGB").save(OUT / f"{c}-moletom.png")
    b.crop((330 * K, 20 * K, 610 * K, 340 * K)).convert("RGB").save(OUT / f"{c}-costas-close.png")
    b.crop((60 * K, 50 * K, 280 * K, 230 * K)).convert("RGB").save(OUT / f"{c}-frente-close.png")
    K = 2; b = base(R / "camiseta-preta.jpg", K)
    x, y, w = g["cam"]; estampa(b, frente, cx=x * K, cy=y * K, larg=w * K, desloc=0.4 * K)
    b.convert("RGB").save(OUT / f"{c}-camiseta.png")
    b = base(R / "bone-preto.jpg", K); x, y, w = g["bone"]; estampa(b, frente, cx=x * K, cy=y * K, larg=w * K, desloc=0.5 * K)
    b.convert("RGB").save(OUT / f"{c}-bone.png")
print("ok")
