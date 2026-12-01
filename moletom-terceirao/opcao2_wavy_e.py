"""Opção 2 — mais versões no modelo das escolhidas D07, D17, D21, D31 (brudy_retro, Ter/cei/rão em escada + ano).
-> opcao2/logo/wavy/E01..E20 + E.jpg"""
import math, sys
from PIL import Image, ImageDraw, ImageFont
from opcao2_wavy import svg, linha, OUT, K
from opcao2_motor import render, L, R, U, P, B
def esc(dx=110, ano="2027", anopx=None, arcos=(.03, .03, .03), px=330, gap_y=270, ano_dx=60, ano_arco=-.08):
    ls = [linha(t, px, 0, 2, 0, a, y=i * gap_y, x=(i - 1) * dx) for i, (t, a) in enumerate(zip(["Ter", "cei", "rão"], arcos))]
    ap = anopx or (170 if ano == "2027" else 260)
    ls.append(linha(ano, ap, 0, 2, 0, ano_arco, y=2 * gap_y + (ap * .5 + 30) + (0 if ano == "2027" else 50), x=dx + ano_dx, fonte="shrik"))
    return ls
LAY = [esc(), esc(ano="‘27"), esc(-110), esc(-110, "‘27"), esc(0), esc(0, "‘27"), esc(160, arcos=(.08, -.06, .08)), esc(80, "2027", 220, ano_dx=-200),
       esc(110, "‘27", 320, ano_dx=-60), esc(130, gap_y=240), esc(-130, gap_y=240, ano="‘27"), esc(110, "27", 300)]
COR = [dict(fill=B, sombra=R, contorno=U, cw=5), dict(fill=L, sombra=R, contorno=U, cw=5), dict(fill=R, sombra=U, contorno=L, cw=5),
       dict(fill=L, sombra=U), dict(fill=B, sombra=U, gap=(R, 12)), dict(fill=L, sombra=P, contorno=U, cw=6), dict(fill=R, sombra=U, gap=(L, 8)),
       dict(fill=B, sombra=P, contorno=R, cw=6)]
V = [(LAY[k % len(LAY)], "brudy", COR[(k * 3) % len(COR)] | dict(ang=[45, 60, 30][k % 3])) for k in range(20)]
if __name__ == "__main__":
    render([(f"E{i+1:02d}", svg(l, f, **o)) for i, (l, f, o) in enumerate(V)], OUT)
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30); cv = Image.new("RGB", (2000, 1920), K)
    for j in range(20):
        n = f"E{j+1:02d}"; im = Image.open(OUT / f"{n}.png").convert("RGB").resize((400, 480)); ImageDraw.Draw(im).text((10, 6), n, font=ft, fill="#FFD84D"); cv.paste(im, ((j % 5) * 400, (j // 5) * 480))
    cv.save(OUT / "E.jpg", quality=88)
