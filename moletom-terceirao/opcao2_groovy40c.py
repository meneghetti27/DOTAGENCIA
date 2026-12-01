"""Opção 2 — mais 40 versões diferentes (C01..C40), combinando fonte × curva × acabamento × layout × cor.
-> opcao2/logo/groovy-curvas/C01..C40 + C1.jpg (1-20) e C2.jpg (21-40)"""
import sys
from opcao2_motor import *
from opcao2_groovy40 import OUT
from PIL import Image, ImageDraw, ImageFont
FT = ["masa", "cherry", "bagel", "masa", "hippie", "vibes", "cherry"]
CV = [("arco", .2, 12), ("sorriso", .2, 12), ("onda", .14, 14), ("arco", .24, 12), ("onda", .1, 10)]
CORES = [(L, U, R), (B, U, R), (R, U, L), (L, R, B), (B, R, U), (P, L, B), (L, U, B)]  # recheio, sombra, contorno
def acab(k, f, d, o):
    return [lambda: camadas_3d(fill=f, dk=d, fora=o, n=60), lambda: camadas_3d(fill=f, dk=d, fora=o, n=90, dx=-1, dy=1.1),
            lambda: camadas_3d(fill=f, dk=d, fora=o, n=50, dx=0, dy=1.4), lambda: camadas_listras(fill=f, cores=(o, d, f, o, d), passo=13),
            lambda: camadas_eco(fill=f, cores=(d, o, d), passo=(16, 18), dk=d), lambda: camadas_listras(fill=f, cores=(o, d, o), passo=18, desloc=(8, 10)),
            lambda: camadas_3d(fill=f, dk=d, fora=o, foraw=24, n=40, sw=10)][k % 7]()
def layout(k, c, a, r, f):
    Y = lambda **x: ln("2027", **({"px": 300, "mt": .02, "curva": "sorriso" if c == "arco" else "arco", "amp": .14, "rot": 8, "barriga": .1} | x))
    T = lambda t, mt=0, **x: ln(t, 400, c, a, r, barriga=.06, ls=.03, mt=mt, **x)
    return [
        [T("TER"), T("CEI", -.04), T("RÃO", .08), Y()],
        [Y(px=220, eq=False, ls=.2), T("TER", .04), T("CEI", -.04), T("RÃO", .08)],
        [T("TERCEI"), T("RÃO", .08), Y(px=260, eq=False)],
        [T("TERCEIRÃO"), Y(px=420, eq=False, mt=.04)],
        [T("TER", tf="translateX(-.35em)"), T("CEI", -.04), T("RÃO", .08, tf="translateX(.35em)"), Y(px=240, eq=False, tf="translateX(.6em) rotate(-8deg)")],
        [T("TER"), T("CEI", -.04), T("RÃO", .08), ln("’27", 480, eq=False, mt=-.1, tf="rotate(-10deg)")],
        [T("TER", tf="rotate(-6deg)"), T("CEI", -.02, tf="rotate(4deg)"), T("RÃO", .1, tf="rotate(-5deg)"), Y(tf="rotate(4deg)")],
        [ln("20", 380, "arco", .1, 8, eq=False), T("TER", -.05), T("CEI", -.04), T("RÃO", .08), ln("27", 380, "sorriso", .1, 8, eq=False, mt=-.02)],
    ][k % 8]
V = []
for k in range(40):
    f = FT[(k * 3) % len(FT)]; c, a, r = CV[(k * 2 + k // 5) % len(CV)]; cor = CORES[(k * 2 + k // 7) % len(CORES)]
    V.append((layout(k, c, a, r, f), acab(k + k // 8, *cor), f, [-8, -4, 0, 6, -10][k % 5]))
if __name__ == "__main__":
    so = sys.argv[1:]
    render([(f"C{i+1:02d}", html(*v)) for i, v in enumerate(V) if not so or f"C{i+1:02d}" in so], OUT)
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    for h, ini in (("C1.jpg", 0), ("C2.jpg", 20)):
        cv = Image.new("RGB", (2000, 1920), "#0A0A0C")
        for j in range(20):
            n = f"C{ini+j+1:02d}"; im = Image.open(OUT / f"{n}.png").convert("RGB").resize((400, 480)); ImageDraw.Draw(im).text((10, 6), n, font=ft, fill="#FFD84D")
            cv.paste(im, ((j % 5) * 400, (j // 5) * 480))
        cv.save(OUT / h, quality=88)
