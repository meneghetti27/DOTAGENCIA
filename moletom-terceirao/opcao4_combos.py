"""Opção 4 — 3 combinações FRENTE + COSTAS (pedido do dono), todas com o MESMO fundo e a mesma modelo:
  1) frente W02 (inteira, sem frases)       · costas W03 (empilhada, sem frases)
  2) frente W01 (inteira, com frases)       · costas W04 (empilhada, com frases)
  3) frente V01 (caderno inteira)           · costas T05 (caderno empilhada)
Fotos: estudio-2 (costas, seedream) e frente-1 (mesma sessão, editada no gemini-3-pro-image a partir da estudio-2).
Saída: opcao4/mockups/combo-N-frente.jpg, combo-N-costas.jpg e combo-N.jpg (lado a lado)."""
from PIL import Image
from opcao4_mockups import aplica, OUT

FRENTE = ("frente-1-1536.png", 770, 800)    # centro x, topo (abaixo do decote em V), coords 1536x2048
COSTAS = ("estudio-2.png", 772, 1000)       # centro x, topo (abaixo da ponta do capuz)
COSTAS_TOPO = 935                           # logo abaixo da ponta do capuz (dono: "mais pra cima")
COMBOS = [  # n, arte frente, largura, centro x frente, topo frente, arte costas, largura costas
    (1, "TERCEIRAO-inteira-transparente.png", 210, 975, 880, "TERCEIRAO-empilhada-transparente.png", 500),   # brasão no peito (lado direito de quem olha)
    (2, "TERCEIRAO-frases-transparente.png", 470, 770, 830, "TERCEIRAO-empilhada-frases-transparente.png", 520),
    (3, "CADERNO-inteira-transparente.png", 470, 770, 830, "CADERNO-empilhada-transparente.png", 430),
]
if __name__ == "__main__":
    for n, af, lf, fx, fy, ac, lc in COMBOS:
        f = aplica(FRENTE[0], af, fx, fy, lf)
        c = aplica(COSTAS[0], ac, COSTAS[1], COSTAS_TOPO, lc)
        f.save(OUT / f"combo-{n}-frente.jpg", quality=93); c.save(OUT / f"combo-{n}-costas.jpg", quality=93)
        h = 2048; f2 = f.resize((1536, h), Image.LANCZOS); c2 = c.resize((1536, h), Image.LANCZOS)
        lado = Image.new("RGB", (3072, h)); lado.paste(f2, (0, 0)); lado.paste(c2, (1536, 0))
        lado.save(OUT / f"combo-{n}.jpg", quality=92)
        print("combo", n)


# ---- closes (zoom na estampa): recorte 3:4 em volta da arte, achada pela cor roxa da tinta ----
import numpy as np
from opcao4_mockups import FOT, K


def close(mock, foto, minw, folga=0.16):
    a = np.asarray(mock).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    d = (b - g > 30) & (r - g > 15)                                   # tinta roxa
    ys, xs = np.nonzero(d)
    x0, x1 = np.percentile(xs, [0.2, 99.8]); y0, y1 = np.percentile(ys, [0.2, 99.8])
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w = max((x1 - x0) * (1 + 2 * folga), (y1 - y0) * (1 + 2 * folga) * 3 / 4, minw); h = w * 4 / 3
    cx = min(max(cx, w / 2), mock.width - w / 2); cy = min(max(cy, h / 2), mock.height - h / 2)
    return mock.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((1500, 2000), Image.LANCZOS)


if __name__ == "__main__":
    for n, *_ in COMBOS:
        f = Image.open(OUT / f"combo-{n}-frente.jpg"); c = Image.open(OUT / f"combo-{n}-costas.jpg")
        close(f, FRENTE[0], 900 if n == 1 else 0).save(OUT / f"combo-{n}-close-frente.jpg", quality=93)
        close(c, COSTAS[0], 0).save(OUT / f"combo-{n}-close-costas.jpg", quality=93)
        print("close", n)
