"""Opção 2 — 20 versões mais groovy/curvadas (A) + 20 bem diferentes (B), todas com 2027.
-> opcao2/logo/groovy-curvas/A01..A20, B01..B20 + folhas A.jpg e B.jpg"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from opcao2_motor import *
OUT = A / "opcao2/logo/groovy-curvas"
def TCR(px=400, curvas=("arco", "arco", "arco"), amp=.12, rot=8, barriga=0, ano=None, mt=-.04, **k):
    ls = [ln(t, px, c, amp, rot, barriga, mt=(0 if i == 0 else (mt + .1 if t == "RÃO" else mt)), **k) for i, (t, c) in enumerate(zip(["TER", "CEI", "RÃO"], curvas))]
    return ls + ([ano] if ano else [])
Y = lambda **k: ln("2027", **({"px": 300, "eq": True, "mt": -.02} | k))
GA = [
 # 01-05 masa (fonte escolhida) curvando
 (TCR(curvas=("arco", "arco", "arco"), amp=.14, rot=9, ano=Y(curva="arco", amp=.14, rot=9)), camadas_3d(fora=R), "masa", -6),
 (TCR(curvas=("sorriso", "sorriso", "sorriso"), amp=.14, rot=9, ano=Y(curva="sorriso", amp=.14, rot=9)), camadas_3d(fora=R), "masa", -6),
 (TCR(curvas=("arco", None, "sorriso"), amp=.16, rot=10, barriga=.12, ano=Y(curva="sorriso", amp=.12, rot=8)), camadas_3d(fora=R), "masa", -6),
 (TCR(curvas=("onda", "onda", "onda"), amp=.10, rot=10, ano=Y(curva="onda", amp=.10, rot=10)), camadas_3d(fora=R), "masa", -6),
 (TCR(curvas=(None, None, None), barriga=.22, ano=Y(barriga=.22)), camadas_3d(fill=B, dk=U, fora=R), "masa", -8),
 # 06-10 listras e ecos anos 70
 (TCR(curvas=("arco", "arco", "arco"), amp=.12, rot=8, ano=Y(curva="arco", amp=.12, rot=8)), camadas_listras(passo=16), "masa", -6),
 (TCR(curvas=("onda", "onda", "onda"), amp=.1, rot=10, ano=Y(curva="onda", amp=.1, rot=10)), camadas_eco(), "masa", -6),
 (TCR(curvas=("sorriso", "sorriso", "sorriso"), amp=.12, rot=8, ano=Y(curva="sorriso", amp=.12, rot=8)), camadas_listras(passo=14, desloc=(6, 8)), "masa", -6),
 (TCR(curvas=("arco", None, "sorriso"), amp=.14, barriga=.15, ano=Y()), camadas_eco(fill=B, cores=(U, R, L)), "masa", -6),
 (TCR(curvas=(None, None, None), barriga=.2, ano=Y(barriga=.2)), camadas_listras(fill=B, cores=(R, U, L, U), passo=16), "masa", -6),
 # 11-15 shrikhand / cherry bomb / chubby (mais groovy de fábrica)
 (TCR(curvas=("arco", "arco", "arco"), amp=.12, rot=8, ano=Y(curva="arco", amp=.12, rot=8)), camadas_3d(fora=R), "shrik", -2),
 (TCR(curvas=("onda", "onda", "onda"), amp=.1, rot=10, ano=Y(curva="onda", amp=.1, rot=10)), camadas_listras(passo=16), "shrik", 0),
 (TCR(curvas=("sorriso", "sorriso", "sorriso"), amp=.12, rot=8, ano=Y(curva="sorriso", amp=.12, rot=8)), camadas_3d(fill=B, fora=R), "cherry", -6),
 (TCR(curvas=("arco", None, "sorriso"), amp=.14, barriga=.12, ano=Y()), camadas_eco(), "cherry", -6),
 (TCR(curvas=(None, None, None), barriga=.2, ano=Y(barriga=.2)), camadas_3d(fora=R), "chubby", -6),
 # 16-20 outras groovy
 (TCR(curvas=("arco", "arco", "arco"), amp=.12, rot=8, ano=Y(curva="arco", amp=.12, rot=8)), camadas_3d(fora=R), "orange", -4),
 (TCR(curvas=("onda", "onda", "onda"), amp=.1, rot=10, ano=Y(curva="onda", amp=.1, rot=10)), camadas_3d(fill=B, fora=R), "hippie", -4),
 (TCR(curvas=("sorriso", "sorriso", "sorriso"), amp=.12, rot=8, ano=Y(curva="sorriso", amp=.12, rot=8)), camadas_listras(passo=16), "yourg", -4),
 (TCR(curvas=("arco", None, "sorriso"), amp=.14, barriga=.14, ano=Y()), camadas_3d(fora=R), "bagel", -6),
 (TCR(curvas=("onda", "onda", "onda"), amp=.1, rot=10, ano=Y(curva="onda", amp=.1, rot=10)), camadas_eco(fill=B, cores=(U, R, L)), "chubby", -4),
]
LINHA = lambda f, **k: [ln("TERCEIRÃO", 400, **k)]
GB = [
 # 01 uma linha em arco grande + 2027 embaixo
 ([ln("TERCEIRÃO", 400, "arco", .3, 14), ln("2027", 300, "sorriso", .1, 6, eq=False, mt=.05)], camadas_3d(fora=R), "masa", -6),
 # 02 uma linha onda, ano pequeno em cima
 ([ln("2027", 200, ls=.3, eq=False, fonte="shrik"), ln("TERCEIRÃO", 400, "onda", .12, 10, mt=.05)], camadas_3d(fora=R), "masa", -6),
 # 03 27 gigante e TERCEIRÃO por cima
 ([ln("27", 900, eq=False), ln("TERCEIRÃO", 300, "arco", .2, 10, mt=-.45, eq=False)], camadas_3d(fill=L, dk=U, fora=R), "masa", -6),
 # 04 neon de contorno
 (TCR(curvas=("arco", None, "sorriso"), amp=.12, ano=Y()), camadas_neon(), "masa", -6),
 # 05 TER CEI RÃO em escada + 2027 vertical lógico
 ([ln("TER", 400, tf="translateX(-.5em)"), ln("CEI", 400, mt=-.04), ln("RÃO", 400, mt=.08, tf="translateX(.5em)"), ln("2027", 220, eq=False, mt=.05, tf="translateX(.9em) rotate(-6deg)", fonte="shrik")], camadas_3d(fora=R), "masa", -6),
 # 06 TERCEI / RÃO 27 (duas linhas)
 ([ln("TERCEI", 400, "arco", .12, 8), ln("RÃO", 400, "sorriso", .12, 8, mt=.08), ln("2027", 220, "onda", .1, 8, eq=False, mt=.02)], camadas_3d(fora=R), "masa", -6),
 # 07 bolhas rubik com listras
 (TCR(curvas=(None, None, None), ano=Y()), camadas_listras(passo=14), "chubby", -4),
 # 08 chicle (retrô cursiva) arco
 ([ln("Terceirão", 400, "arco", .2, 10), ln("2027", 260, eq=False, mt=0)], camadas_3d(fill=B, fora=R), "chicle", -4),
 # 09 titan sólida com eco grande
 (TCR(curvas=("arco", "arco", "arco"), amp=.08, rot=5, ano=Y()), camadas_eco(passo=(18, 20), cores=(U, P, R, L)), "titan", -6),
 # 10 londrina + 2027 marker
 (TCR(curvas=(None, None, None), ano=ln("2027", 300, eq=False, fonte="marker", tf="rotate(-6deg)", mt=-.15)), camadas_3d(fora=R), "londrina", -4),
 # 11 hippie vintage
 (TCR(curvas=("onda", "onda", "onda"), amp=.08, rot=6, mt=.06, ano=Y()), camadas_3d(fora=R), "hippie", -2),
 # 12 magic retro
 (TCR(curvas=("arco", None, "sorriso"), amp=.1, ano=Y()), camadas_neon(cor=B, brilho=R), "shrik", -4),
 # 13 retrovibes listrado
 (TCR(curvas=(None, None, None), ano=Y()), camadas_listras(passo=14), "rvibes", -2),
 # 14 brudy retro sobe (perspectiva)
 (TCR(curvas=("sobe", "sobe", "sobe"), amp=.12, rot=4, ano=Y(curva="sobe", amp=.12, rot=4)), camadas_eco(), "masa", -6),
 # 15 chemy retro
 (TCR(curvas=("arco", "arco", "arco"), amp=.1, rot=6, ano=Y()), camadas_eco(), "chemy", -2),
 # 16 retro boldy branco
 (TCR(curvas=(None, None, None), barriga=.12, ano=Y()), camadas_3d(fill=B, dk=U, fora=L, foraw=10), "boldy", -6),
 # 17 bungee bloco reto contraste
 (TCR(px=400, curvas=(None, None, None), mt=.06, ano=Y()), camadas_3d(fill=L, dk=U, n=30, dx=1, dy=1, fora=R), "bungee", 0),
 # 18 2027 grande + TERCEIRÃO pequeno em cima (inverte hierarquia)
 ([ln("TERCEIRÃO", 260, "arco", .15, 8, eq=False), ln("2027", 620, eq=False, mt=-.05)], camadas_3d(fora=R), "masa", -6),
 # 19 retro cool fino com sombra para a esquerda
 (TCR(curvas=("onda", "onda", "onda"), amp=.08, rot=8, ano=Y()), camadas_3d(dx=-1, dy=1.2, fora=R), "rcool", 6),
 # 20 groovy vibes com listras deslocadas
 (TCR(curvas=("arco", None, "sorriso"), amp=.12, ano=Y()), camadas_listras(passo=14, desloc=(8, 10)), "vibes", -4),
]
def folha(prefixo, n, nome):
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    c = Image.new("RGB", (5 * 400, 4 * 480), "#0A0A0C")
    for k in range(n):
        im = Image.open(OUT / f"{prefixo}{k+1:02d}.png").convert("RGB").resize((400, 480)); ImageDraw.Draw(im).text((10, 6), f"{prefixo}{k+1:02d}", font=ft, fill="#FFD84D")
        c.paste(im, ((k % 5) * 400, (k // 5) * 480))
    c.save(OUT / nome, quality=88)
if __name__ == "__main__":
    so = sys.argv[1:]
    lista = [(f"{p}{i+1:02d}", html(l, c, f, s)) for p, G in (("A", GA), ("B", GB)) for i, (l, c, f, s) in enumerate(G)]
    render([x for x in lista if not so or x[0] in so], OUT)
    folha("A", 20, "A.jpg"); folha("B", 20, "B.jpg")
