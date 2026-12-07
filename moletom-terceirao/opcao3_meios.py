"""Opção 3 — 30 opções para a parte de baixo do título (letras 02 yesteryear e 11 mr-dafoe): 15 vetores/arranjos × 2 letras.
-> opcao3/meios/M01..M30 + folhas"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import opcao3_30 as o
from opcao3_capelo import capelo
A = o.A; OUT = A / "opcao3/meios"; OUT.mkdir(parents=True, exist_ok=True)
C, BG = "#E4CFF7", "#0A0A0C"
G = lambda body, vb="-300 -170 600 340", w=560: f'<svg viewBox="{vb}" width="{w}" style="display:block;margin:6px auto" fill="{BG}" stroke="{C}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">{body}</svg>'
T = lambda x, y, s, txt, fam="O", ls=8: f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{fam}" font-weight="600" font-size="{s}" letter-spacing="{ls}" fill="{C}" stroke="none">{txt}</text>'
star = lambda x, y, r: f'<path d="M{x} {y-r} l{r*.25} {r*.75} {r*.75} {r*.25} -{r*.75} {r*.25} -{r*.25} {r*.75} -{r*.25} -{r*.75} -{r*.75} -{r*.25} {r*.75} -{r*.25}z" fill="{C}" stroke="none"/>'
cap = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><path d="M-48 -4 v26 q48 20 96 0 v-26"/><path d="M0 -50 L95 -18 L0 14 L-95 -18 Z"/><path d="M0 -18 Q50 -10 62 8 V36" fill="none"/><path d="M56 36 h12 l4 20 h-20 z"/></g>'
def louro(sx):
    f = "".join(f'<ellipse cx="{sx*(150+8*i)}" cy="{-90+30*i}" rx="22" ry="9" transform="rotate({sx*(60-12*i)} {sx*(150+8*i)} {-90+30*i})"/>' for i in range(7))
    return f'<g fill="none"><path d="M{sx*140} -110 Q{sx*190} 0 {sx*120} 110"/>{f}</g>'
fita = lambda y, txt, w=420: (f'<path d="M{-w/2-60} {y-28} h50 v56 h-50 l22 -28z M{w/2+60} {y-28} h-50 v56 h50 l-22 -28z"/><path d="M{-w/2} {y-36} h{w} v62 h-{w}z"/>'
                              f'<path d="M{-w/2} {y+26} l-20 12 v-20 M{w/2} {y+26} l20 12 v-20" fill="none"/>' + T(0, y+12, 36, txt))
livros = '<path d="M-120 60 h240 v34 h-240z M-100 26 h200 v34 h-200z M-110 -8 h220 v34 h-220z"/><path d="M-90 60 v34 M-75 26 v34 M90 -8 v34" fill="none"/>'
lapis = lambda r: f'<g transform="rotate({r})"><path d="M-150 -14 h250 l40 14 -40 14 h-250z"/><path d="M100 -14 v28 M-120 -14 v28 M-150 -14 v28" fill="none"/></g>'
sol = "".join(f'<line x1="{170*__import__("math").cos(a/57.3):.0f}" y1="{-170*__import__("math").sin(a/57.3)+60:.0f}" x2="{230*__import__("math").cos(a/57.3):.0f}" y2="{-230*__import__("math").sin(a/57.3)+60:.0f}"/>' for a in range(15, 170, 15))
VET = [
 ("capelo + diploma", capelo(C, BG)),
 ("capelo entre louros", G(louro(-1) + louro(1) + cap(0, -10, 1.2) + T(0, 105, 40, "2027", ls=10))),
 ("27 entre louros", G(louro(-1) + louro(1) + T(0, 70, 220, "27", "S", 0) + cap(20, -95, .8))),
 ("faixa com 2027", G(cap(0, -70, 1.1) + fita(70, "TURMA DE 2027"))),
 ("livros + capelo", G(livros + cap(0, -50, 1.1) + star(-170, -60, 18) + star(170, -80, 14))),
 ("lápis cruzados", G(lapis(-20) + lapis(200) + cap(0, -40, 1) + star(0, 110, 16))),
 ("sol nascendo", G(sol + '<path d="M-150 60 a150 150 0 0 1 300 0"/><line x1="-280" y1="60" x2="280" y2="60"/>' + cap(0, 0, 1))),
 ("selo EST 2027", G('<circle r="130"/><circle r="112" fill="none" stroke-width="3"/>' + T(0, -40, 40, "EST.") + T(0, 40, 110, "27", "S", 0) + star(-170, 0, 22) + star(170, 0, 22))),
 ("só estrelas e linha", G(star(0, -20, 50) + star(-120, 10, 22) + star(120, 10, 22) + '<line x1="-260" y1="90" x2="260" y2="90"/><line x1="-200" y1="108" x2="200" y2="108" stroke-width="3"/>')),
 ("capelos voando", G(cap(-140, 10, .9).replace("translate", "rotate(-20) translate") + cap(0, -50, 1.1) + cap(150, 20, .85).replace("translate", "rotate(18) translate") + star(-60, 90, 14) + star(80, 100, 12))),
 ("diploma com fita", G('<rect x="-230" y="-30" width="460" height="64" rx="32"/><ellipse cx="230" cy="2" rx="16" ry="32"/><path d="M-20 -30 v64 M20 -30 v64"/><path d="M0 34 l-40 60 l20 -4 l6 18 l14 -74 l14 74 l6 -18 l20 4z"/>' + star(-250, -90, 18) + star(250, -100, 14))),
 ("número romano III", G(T(0, 60, 170, "III", "O", 30) + '<line x1="-230" y1="-90" x2="230" y2="-90"/><line x1="-230" y1="90" x2="230" y2="90"/>' + star(-260, 0, 18) + star(260, 0, 18))),
 ("brasão com capelo", G('<path d="M-120 -120 h240 v90 q0 120 -120 160 q-120 -40 -120 -160z"/>' + cap(0, -40, 1) + T(0, 70, 44, "2027"))),
 ("relógio 'última volta'", G('<circle r="120"/><circle r="8" fill="#E4CFF7"/><line x1="0" y1="0" x2="0" y2="-80"/><line x1="0" y1="0" x2="60" y2="30"/>' + "".join(f'<line x1="0" y1="-120" x2="0" y2="-102" transform="rotate({a})"/>' for a in range(0, 360, 30)) + T(0, 165, 30, "ÚLTIMO ANO"), "-300 -170 600 360")),
 ("sem vetor, só linhas", G('<line x1="-260" y1="0" x2="260" y2="0"/>' + star(0, 0, 26).replace('fill="#E4CFF7"', f'fill="{C}"'), "-300 -40 600 80")),
]
FS = ["yesteryear", "mr-dafoe"]
if __name__ == "__main__":
    nomes = []
    for fi, f in enumerate(FS):
        for vi, (nome, svg) in enumerate(VET):
            k = fi * 15 + vi + 1
            h = o.costas(o.V[0], C)
            a = h.index(capelo(C, BG)); h = h[:a] + svg + h[a + len(capelo(C, BG)):]
            p = OUT / "_t.html"; p.write_text(h.replace("script/norican.woff2", f"script/{f}.woff2"))
            subprocess.run(["node", str(A.parent / "tools/html-to-png-exato.js"), str(p), str(OUT / f"M{k:02d}.png"), "1500", "1800"], check=True)
            nomes.append((f"M{k:02d}", f"{f[:4]} · {nome}"))
    p.unlink()
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
    for s in (0, 15):
        cv = Image.new("RGB", (2500, 1500), BG)
        for j, (n, t) in enumerate(nomes[s:s+15]):
            im = Image.open(OUT / f"{n}.png").convert("RGB").crop((100, 250, 1400, 1550)).resize((500, 500))
            ImageDraw.Draw(im).text((8, 6), f"{n} {t}", font=ft, fill="#FFD84D"); cv.paste(im, ((j % 5) * 500, (j // 5) * 500))
        cv.save(OUT / f"meios-{s//15+1}.jpg", quality=90)
