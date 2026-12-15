"""Opção 4: 3 mockups realistas (foto de moletom preto liso gerada no ElevenLabs/Seedream 5 Pro + estampa aplicada em código).
Saída: opcao4/mockups/mockup-*.jpg (alta) e versão leve. Cor da tinta = #996BB3 exato (vem do PNG transparente).
Técnica (melhorada em relação ao mockup_foto.py):
- foto ampliada 2x; arte encaixada abaixo da ponta do capuz;
- deformação pelo relevo do pano (gradiente da luminância borrada);
- sombreamento: luminância local ÷ mediana do tecido (dobras escurecem / luz clareia a tinta);
- textura do tecido passa por cima da tinta (passa-alta da foto somado à tinta) + grão leve;
- borda levemente amaciada (tinta absorvida no algodão)."""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
from pathlib import Path

AQ = Path(__file__).parent / "opcao4"
FOT = AQ / "mockups/fotos"; FIN = AQ / "final"; OUT = AQ / "mockups"
K = 2


def aplica(foto, arte, cx, topo, larg, desloc=10.0, forca=1.0):
    base = Image.open(FOT / foto).convert("RGB")
    base = base.resize((base.width * K, base.height * K), Image.LANCZOS)
    arte = Image.open(FIN / arte).convert("RGBA"); arte = arte.crop(arte.getbbox())
    m = int(arte.width * 0.05)
    pad = Image.new("RGBA", (arte.width + 2 * m, arte.height + 2 * m), (0, 0, 0, 0)); pad.paste(arte, (m, m)); arte = pad
    W = int(larg * K * (1 + 2 * 0.05)); H = int(arte.height * W / arte.width)
    arte = arte.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.7))
    x0 = int(cx * K - W / 2); y0 = int(topo * K - m * W / (arte.width or 1))
    reg = np.asarray(base.crop((x0, y0, x0 + W, y0 + H)).convert("L")).astype(float)
    Lb = ndimage.gaussian_filter(reg, 5)
    ref = np.median(Lb)
    sombra = np.clip((Lb + 8) / (ref + 8), 0.5, 1.45) ** forca
    gy, gx = np.gradient(ndimage.gaussian_filter(reg, 14))
    s = max(np.abs(gx).max(), np.abs(gy).max()) + 1e-6
    a = np.asarray(arte).astype(float)
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    a = np.dstack([ndimage.map_coordinates(a[..., c], [yy + gy / s * desloc * K, xx + gx / s * desloc * K], order=1, mode="nearest") for c in range(4)])
    textura = reg - ndimage.gaussian_filter(reg, 2.5)                       # trama do moletom
    rgb = a[..., :3] * sombra[..., None] * 0.95 + textura[..., None] * 2.2
    rgb += np.random.default_rng(3).normal(0, 3.5, rgb.shape)
    alpha = a[..., 3] / 255 * 0.95 * (ndimage.gaussian_filter((reg < 110).astype(float), 3))
    img = np.asarray(base).astype(float)
    sub = img[y0:y0 + H, x0:x0 + W]
    sub[:] = sub * (1 - alpha[..., None]) + rgb.clip(0, 255) * alpha[..., None]
    return Image.fromarray(img.clip(0, 255).astype(np.uint8))


CFG = [  # foto, arte, centro x, topo (y logo abaixo da ponta do capuz), largura — coordenadas da foto original 1536x2048
    ("estudio-2.png", "TERCEIRAO-inteira-transparente.png", 772, 1000, 660, "mockup-1-inteira"),
    ("rua-1.png", "TERCEIRAO-empilhada-transparente.png", 790, 1135, 500, "mockup-2-empilhada"),
    ("escola-2.png", "TERCEIRAO-frases-transparente.png", 792, 1015, 690, "mockup-3-frases"),
]
if __name__ == "__main__":
    for foto, arte, cx, topo, larg, nome in CFG:
        im = aplica(foto, arte, cx, topo, larg)
        im.save(OUT / f"{nome}.jpg", quality=95)
        im.resize((im.width // 2, im.height // 2), Image.LANCZOS).save(OUT / f"{nome}-leve.jpg", quality=90)
        print(nome, im.size)
