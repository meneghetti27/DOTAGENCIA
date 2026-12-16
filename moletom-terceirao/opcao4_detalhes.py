"""Opção 4 — troca as estrelinhas (dono: "só uma e não 4") por detalhes de exclamação e movimento.
Fica 1 estrelinha (a de cima). Nas outras posições entram !!, linhas de movimento e estouro de impacto,
recortados das folhas geradas no ElevenLabs (opcao4/eleven7: X1 = traço bolha, Y1 = traço caderno).
Originais em opcao4/final/antes-estrelas/."""
from PIL import Image
import numpy as np
from scipy import ndimage as ndi
from pathlib import Path
F = Path(__file__).parent / "opcao4/final"; E = Path(__file__).parent / "opcao4/eleven7"
COR = (0x99, 0x6B, 0xB3)

def recorte(folha, caixa):
    im = np.array(Image.open(E / f"{folha}.png").convert("RGB")).astype(int)[caixa[1]:caixa[3], caixa[0]:caixa[2]]
    lum = im.max(axis=2); a = lum > 45
    lab, n = ndi.label(ndi.binary_dilation(a, iterations=9))
    tam = ndi.sum(np.ones_like(lab), lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i, t in enumerate(tam) if t > 400])  # tira sujeira de outros elementos
    al = (np.clip((lum - 20) * 255 / 120, 0, 255) * keep).astype(np.uint8)
    out = np.dstack([np.full(al.shape, c, np.uint8) for c in COR] + [al])
    im = Image.fromarray(out, "RGBA"); return im.crop(im.getbbox())

EL = {
    "bolha": dict(ex=recorte("X1", (815, 20, 1095, 335)), um=recorte("X1", (120, 15, 290, 335)), mov=recorte("X1", (45, 345, 310, 530)), bum=recorte("X1", (800, 505, 1010, 685))),
    "caderno": dict(ex=recorte("Y1", (785, 25, 1070, 360)), um=recorte("Y1", (170, 25, 318, 360)), mov=recorte("Y1", (38, 365, 292, 530)), bum=recorte("Y1", (1028, 512, 1240, 690))),
}

def estrelas(a):
    lab, n = ndi.label(ndi.binary_dilation(a, iterations=2)); out = []
    for i, s in enumerate(ndi.find_objects(lab)):
        h = s[0].stop - s[0].start; w = s[1].stop - s[1].start
        fill = (a[s] & (lab[s] == i + 1)).sum() / (h * w)
        if 150 < w < 360 and 200 < h < 520 and fill < 0.26 and 0.55 < w / h < 1.0:
            out.append(dict(id=i + 1, cx=(s[1].start + s[1].stop) / 2, cy=(s[0].start + s[0].stop) / 2, h=h))
    return lab, out

# posição da estrelinha -> o que entra (None = fica a estrelinha)
#  inteira: estrela de cima fica; esquerda = movimento; baixo-esq = estouro; baixo-dir = !!
#  empilhada: cima-dir fica; cima-esq = ! (um só, alto); baixo-esq = movimento; baixo-dir = estouro
ARTES = {
    "TERCEIRAO-inteira": ("bolha", "inteira"), "TERCEIRAO-frases": ("bolha", "inteira"),
    "TERCEIRAO-empilhada": ("bolha", "empilhada"), "TERCEIRAO-empilhada-frases": ("bolha", "empilhada"),
    "CADERNO-inteira": ("caderno", "inteira"), "CADERNO-empilhada": ("caderno", "empilhada"),
}
ESC = dict(ex=1.45, um=1.45, mov=1.6, bum=2.0)
ROT = dict(ex=8, um=8, mov=8, bum=0)  # dono: exclamação estava virada pro lado errado
SEM = {"mov", "bum"}  # dono: "não tá legal esses 3 riscos nem o risco debaixo" -> só apagar a estrelinha

def papel(st, todas, layout, W):
    cima = min(todas, key=lambda e: e["cy"])
    if layout == "inteira":
        if st is cima: return None
        resto = sorted([e for e in todas if e is not cima], key=lambda e: e["cy"])
        if st is resto[0]: return "mov"
        return "bum" if st["cx"] < W / 2 else "ex"
    topo = sorted(todas, key=lambda e: e["cy"])[:2]
    if st in topo: return None if st["cx"] > W / 2 else "um"
    return "mov" if st["cx"] < W / 2 else "bum"

for nome, (estilo, layout) in ARTES.items():
    base = Image.open(F / "antes-estrelas" / f"{nome}-transparente.png").convert("RGBA")
    arr = np.array(base); a = arr[..., 3] > 40
    lab, sts = estrelas(a); assert len(sts) == 4, (nome, len(sts))
    for st in sts:
        p = papel(st, sts, layout, base.width)
        if p is None: continue
        arr[..., 3][lab == st["id"]] = 0
    art = Image.fromarray(arr, "RGBA")
    for st in sts:
        p = papel(st, sts, layout, base.width)
        if p is None: continue
        if p in SEM: continue
        el = EL[estilo][p]; k = ESC[p] * (1.0 if estilo == "bolha" else 1.05)
        el = el.resize((round(el.width * k), round(el.height * k)), Image.LANCZOS)
        rot = ROT[p] * (1 if st["cx"] > base.width / 2 else -1) if p != "mov" else (-4 if st["cx"] < base.width / 2 else 4)
        el = el.rotate(rot, resample=Image.BICUBIC, expand=True)
        x = min(max(round(st["cx"] - el.width / 2), 0), art.width - el.width)
        y = min(max(round(st["cy"] - el.height / 2), 0), art.height - el.height)
        art.alpha_composite(el, (x, y))
    art.save(F / f"{nome}-transparente.png")
    preto = Image.new("RGB", (art.width + 240, art.height + 240), (0, 0, 0)); preto.paste(art, (120, 120), art)
    preto.save(F / f"{nome}-preto.png"); print(nome, [papel(s, sts, layout, base.width) for s in sts])
