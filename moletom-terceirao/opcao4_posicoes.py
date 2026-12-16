"""Opção 4 — 54 versões de posicionamento (9 por arte) de 1 estrelinha + exclamação, sem encostar nas letras.
Dono: "não dá pra ficar em cima da letra... faz tipo 50 versões de posicionamento, bota número pra eu escolher (um de cada)".
Saída: opcao4/posicoes/NN.png (fundo preto) + folha-<arte>.jpg. Base = arte original sem as 4 estrelinhas."""
import sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy import ndimage as ndi
from pathlib import Path
sys.argv = sys.argv[:1]
import importlib.util
spec = importlib.util.spec_from_file_location("d", Path(__file__).parent / "opcao4_detalhes.py")
src = open(spec.origin).read().split("for nome, (estilo, layout) in ARTES.items():")[0]
ns = {"__file__": spec.origin}; exec(src, ns)
EL, ARTES, estrelas = ns["EL"], ns["ARTES"], ns["estrelas"]
F = Path(__file__).parent / "opcao4/final"; OUT = Path(__file__).parent / "opcao4/posicoes"; OUT.mkdir(exist_ok=True)
MARGEM = 38
# escolhas do dono (16/12): número -> tira a estrelinha? Essas viram as artes finais em opcao4/final/
ESCOLHA = {7: True, 17: False, 20: False, 36: False, 43: False, 53: True}  # folga mínima entre elemento e letra (px na arte ~2400)

def escala(im, k): return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)

# alvos em fração do quadro (o elemento vai pro ponto LIVRE mais próximo do alvo)
A = dict(TL=(.10, .22), TM=(.52, .10), TR=(.90, .22), L=(.03, .48), R=(.97, .48), ML=(.04, .62), MR=(.96, .62),
         BL=(.10, .82), BR=(.90, .82), B=(.50, .99))
# (lugar da estrelinha, lugar da exclamação, tipo de exclamação)
V_INT = [("TM", "BR", "ex"), ("TM", "BL", "ex"), ("TR", "L", "um"), ("TL", "R", "um"), ("BL", "R", "ex"),
         ("TM", "MR", "um"), ("BR", "TR", "ex"), ("TL", "BR", "ex"), ("R", "ML", "ex")]
# empilhada: alvos dos lados, na altura do TER (T), CEI (M) e RÃO (B), e perto do 2027 (Z)
A.update(LT=(.05, .38), LM=(.04, .57), LB=(.04, .75), RT=(.96, .40), RM=(.96, .57), RB=(.96, .75), ZL=(.18, .94), ZR=(.84, .94))
V_EMP = [("RT", "LM", "um"), ("LT", "RM", "um"), ("RB", "LT", "um"), ("LB", "RT", "um"), ("RM", "LB", "um"),
         ("LM", "RB", "um"), ("ZR", "LT", "um"), ("RT", "ZL", "ex"), ("LT", "ZR", "ex")]

def livres(maska, w, h):
    """centros onde um retângulo w×h não encosta na arte (dilatada pela margem) e cabe no quadro"""
    m = ndi.binary_dilation(maska, iterations=MARGEM).astype(np.int32)
    ii = np.pad(m.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    H, W = m.shape; ok = np.zeros_like(m, bool)
    s = ii[h:, w:] - ii[:-h, w:] - ii[h:, :-w] + ii[:-h, :-w]   # soma no retângulo com canto em (y,x)
    ok[h // 2: h // 2 + s.shape[0], w // 2: w // 2 + s.shape[1]] = s == 0
    return ok

RAIO = 0.11  # só aceita lugar livre até essa distância do alvo (fração da altura); senão diminui o elemento

def perto(ok, alvo, ocup, raio=None):
    ys, xs = np.nonzero(ok & ~ocup)
    if len(xs) == 0: return None
    d = (xs - alvo[0]) ** 2 + (ys - alvo[1]) ** 2; i = np.argmin(d)
    if raio is not None and d[i] > raio ** 2: return None
    return xs[i], ys[i]

n = 0; fonte = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 54)
for nome, (estilo, layout) in ARTES.items():
    orig = Image.open(F / "antes-estrelas" / f"{nome}-transparente.png").convert("RGBA")
    arr = np.array(orig); a = arr[..., 3] > 40; lab, sts = estrelas(a)
    cima = min(sts, key=lambda e: e["cy"]); comp = lab == cima["id"]
    s_arr = arr.copy(); s_arr[..., 3][~comp] = 0
    star = Image.fromarray(s_arr, "RGBA"); star = star.crop(star.getbbox())
    for st in sts:  # apaga a estrelinha + o contorno suave em volta (sem tocar nas letras vizinhas)
        reg = ndi.binary_dilation(lab == st["id"], iterations=10) & ((lab == 0) | (lab == st["id"]))
        arr[..., 3][reg] = 0
    # pedaços soltos da estrelinha (traço que não encostava nela): tudo que estiver INTEIRO dentro da caixa dela + 60 px
    lab0, _ = ndi.label(arr[..., 3] > 8)
    objs = ndi.find_objects(lab0)
    for st in sts:
        ys, xs = np.nonzero(lab == st["id"]); x0, x1, y0, y1 = xs.min() - 60, xs.max() + 60, ys.min() - 60, ys.max() + 60
        for j, o in enumerate(objs):
            if o and o[1].start >= x0 and o[1].stop <= x1 and o[0].start >= y0 and o[0].stop <= y1:
                arr[..., 3][o][lab0[o] == j + 1] = 0
    base = Image.fromarray(arr, "RGBA"); mask = arr[..., 3] > 30
    W, H = base.size
    k = 1.0 if layout == "inteira" else 0.8
    els = {"s": escala(star, 1.0 if layout == "inteira" else 0.85), "ex": escala(EL[estilo]["ex"], 1.45 * k + .1),
           "um": escala(EL[estilo]["um"], 1.45 * k + .15)}
    tiles = []
    for vs, ve, tipo in (V_INT if layout == "inteira" else V_EMP):
        n += 1; art = base.copy(); ocup = np.zeros(mask.shape, bool)
        for lugar, chave in ((ve, tipo), (vs, "s")):
            el = els[chave]
            if chave == "s" and ESCOLHA.get(n): continue  # escolhida "sem o brilhinho"
            if chave != "s":
                lado = 1 if A[lugar][0] > .5 else -1
                el = el.rotate(8 * lado, resample=Image.BICUBIC, expand=True)
            alvo = (A[lugar][0] * W, A[lugar][1] * H); p = None; tent = 0
            while p is None:  # não coube perto do alvo: vai diminuindo (depois de 2 tentativas aceita o livre mais perto)
                ok = livres(mask | ocup, el.width, el.height)
                p = perto(ok, alvo, np.zeros_like(ok), RAIO * H if tent < 2 else None)
                if p is None: el = escala(el, .87); tent += 1
            x, y = p[0] - el.width // 2, p[1] - el.height // 2
            art.alpha_composite(el, (x, y))
            ocup[max(y, 0):y + el.height, max(x, 0):x + el.width] = True
        preto = Image.new("RGB", (W + 240, H + 240)); preto.paste(art, (120, 120), art)
        preto.save(OUT / f"{n:02d}.png")
        if n in ESCOLHA:
            art.save(F / f"{nome}-transparente.png"); preto.save(F / f"{nome}-preto.png"); print("  final:", n, nome)
        t = preto.copy(); t.thumbnail((620, 620)); c = Image.new("RGB", (660, 720), (0, 0, 0))
        c.paste(t, ((660 - t.width) // 2, 80 + (620 - t.height) // 2))
        ImageDraw.Draw(c).text((20, 10), f"{n:02d}", fill=(255, 214, 80), font=fonte); tiles.append(c)
    folha = Image.new("RGB", (660 * 3 + 40, 720 * 3 + 40), (40, 40, 44))
    for i, t in enumerate(tiles): folha.paste(t, (10 + (i % 3) * 670, 10 + (i // 3) * 730))
    folha.save(OUT / f"folha-{nome}.jpg", quality=85); print(nome, n)
