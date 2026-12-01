"""Os 7 escolhidos do top 30 (01, 02, 18, 19, 21, 26, 27), revisados: brudy com letras mais soltas (legível),
ano da 21 afastado do T. Fundo escuro + transparente -> opcao2/logo/escolhidos/"""
import copy
from opcao2_gscript import V, svg, render, A
from PIL import Image
OUT = A / "opcao2/logo/escolhidos"
ESC = [("01", 1), ("02", 41), ("18", 42), ("19", 93), ("21", 32), ("26", 91), ("27", 92)]
lista = []
for n, g in ESC:
    l, f, o = copy.deepcopy(V[g - 1])
    if f == "brudy": o["ls"] = .035
    if g == 32:
        for w in l:
            if w["txt"] == "2027": w["x"], w["y"] = -400, -330
    lista += [(n, svg(l, f, **o)), (n + "-transparente", svg(l, f, **o, fundo=False))]
render(lista, OUT)
fs = [Image.open(OUT / f"{n}.png").convert("RGB").crop((0, 250, 1500, 1550)).resize((600, 520)) for n, _ in ESC]
cv = Image.new("RGB", (2400, 1040), "#0A0A0C")
for i, im in enumerate(fs): cv.paste(im, ((i % 4) * 600, (i // 4) * 520))
cv.save(OUT / "escolhidos.jpg", quality=90)
