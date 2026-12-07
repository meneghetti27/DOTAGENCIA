"""Aplicações extras das combinações A/B/C: adesivos de vinil em superfícies reais + stories do Instagram.
-> final-escolhas/aplicacoes/<c>-adesivos.png, <c>-story.png"""
import sys, subprocess; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from pathlib import Path
from PIL import Image
import adesivo_cenas as ad
AQ = Path(__file__).parent; T = AQ / "transparentes"; OUT = AQ / "aplicacoes"
L = lambda n: (lambda im: im.crop(im.getbbox()))(Image.open(T / f"{n}.png").convert("RGBA"))
CENAS = {"A": dict(tx="brick_wall_001", esc=.7, brilho=.55, luz=(.45, .45), itens=[("A-costas", 300, 420, 140, 0, 0, -6), ("A-frente", 520, 1020, 380, 0, 0, 8)]),
         "B": dict(tx="concrete_wall_008", esc=1.1, brilho=.62, luz=(.55, .4), itens=[("B-costas", 420, 360, 170, 0, .02, -7), ("B-frente", 480, 1000, 470, 0, 0, 10)]),
         "C": dict(tx="black_painted_planks", esc=.9, brilho=.9, luz=(.5, .35), itens=[("C-frente", 400, 380, 300, .05, 0, 10), ("C-costas", 520, 1000, 240, .04, 0, -6)])}
ad.sem_brilhos = lambda im: im.crop(im.getbbox())  # mantém todos os pedaços (o escudo tem texto solto)
from PIL import ImageDraw
def placa(arte, larg, forma):
    """adesivo escuro (a arte lilás de linha some no vinil branco): placa #120D18 com fio branco de recorte"""
    a = arte.resize((larg, int(larg * arte.height / arte.width)), Image.LANCZOS); m = int(larg * .09)
    c = Image.new("RGBA", (a.width + 2 * m, a.height + 2 * m), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    box = (4, 4, c.width - 4, c.height - 4)
    (d.ellipse if forma == "o" else (lambda b, **k: d.rounded_rectangle(b, radius=m, **k)))(box, fill=(18, 13, 24, 255), outline=(246, 244, 248, 255), width=max(6, larg // 70))
    c.alpha_composite(a, (m, m)); return c
for c, g in CENAS.items():
    base, Lum = ad.superficie(g["tx"], g["esc"], g["brilho"], g["luz"])
    for n, larg, x, y, kx, ky, giro in g["itens"]:
        st = ad.perspectiva(placa(L(n), larg, "o" if n == "C-frente" else "r") if c == "C" else ad.adesivo(L(n), larg), kx, ky, giro); base = ad.cola(base, Lum, st, x, y)
    ad.acabamento(base).save(OUT / f"{c}-adesivos.png")
U = lambda p: "file://" + str(Path(p).resolve())
FF = f"@font-face{{font-family:K;src:url('{U(AQ.parent/'fontes/space-grotesk-700.woff2')}')}}"
TXT = {"A": ("FALTAM", "100 DIAS"), "B": ("BAILE DO", "TERCEIRÃO"), "C": ("FORMATURA", "DEZ · 2027")}
for c, (t1, t2) in TXT.items():
    h = (f"<html><head><meta charset=utf-8><style>{FF}body{{margin:0;width:1080px;height:1920px;background:radial-gradient(ellipse 70% 45% at 50% 45%,#2E1A40,#0A0A0C 75%);color:#E4CFF7;font-family:K;overflow:hidden}}"
         ".top{position:absolute;left:80px;right:80px;top:110px;display:flex;justify-content:space-between;font-size:30px;letter-spacing:.2em;opacity:.8}"
         ".t{position:absolute;left:0;right:0;bottom:260px;text-align:center}.t b{display:block;font-size:150px;line-height:.95;color:#fff}.t span{font-size:46px;letter-spacing:.3em}"
         ".bar{position:absolute;left:80px;right:80px;bottom:150px;height:6px;border-radius:3px;background:#3E2353}.bar i{display:block;width:62%;height:100%;border-radius:3px;background:#996BB3}</style></head><body>"
         f"<div class=top><span>TERCEIRÃO 2027</span><span>MÃE DE DEUS</span></div>"
         f"<img src='{U(T/(c+'-costas.png'))}' style='position:absolute;left:90px;top:240px;width:900px;height:1080px;object-fit:contain'>"
         f"<div class=t><span>{t1}</span><b>{t2}</b></div><div class=bar><i></i></div></body></html>")
    p = OUT / "_s.html"; p.write_text(h)
    subprocess.run(["node", str(AQ.parents[1] / "tools/html-to-png-exato.js"), str(p), str(OUT / f"{c}-story.png"), "1080", "1920"], check=True); p.unlink()
print("ok")
