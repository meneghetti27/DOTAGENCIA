"""Versão aprovada (07/12): A = groovy G06 (lilás com borda branca) frente+costas; B = costas com '27 (B04, 7 ajustado);
C = costas Terceirão/2027 reto + capelo, frente logo redondo com 2027 e capelo com diploma. Anteriores em descartadas/."""
import sys, re, copy, shutil, math; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from pathlib import Path
from PIL import Image
import numpy as np
from opcao2_motor import render
import opcao2_wavy as w, opcao2_wavy_e as e, opcao2_gscript as g
AQ = Path(__file__).parent.resolve(); T = AQ / "transparentes"; P = AQ / "previas"; A0 = AQ.parent
src = open(A0 / 'opcao2_gscript.py').read(); a = src.index("    filtro = (")
filtro = eval(src[a + len("    filtro = "):src.index("\n    js = (", a)].strip(), {"seed": 7})
L, LL, R, U, B = "#E4CFF7", "#D2B8EC", "#996BB3", "#3E2353", "#FFFFFF"
def groovy(fill, borda, sombra, afina, cor_afina, ano_fill):
    l, f, o = w.V[30]
    ls = e.esc(0, "2027", 100, arcos=(0, 0, 0), gap_y=300, ano_dx=0, ano_arco=0)
    ls[1]["px"] = 420; ls[1]["y"] += 25; ls[2]["y"] += 20; ls[-1].update(x=0, y=760, px=100, arco=-.15)
    o = dict(o); o.update(giro=0, fill=fill, sombra=sombra, gap=(borda, 12))
    h = w.svg(ls, f, **o)
    i0 = h.index(f'<g fill="{fill}">'); i1 = h.index("</g>", i0)
    g = h[i0:i1]
    if afina: g = g.replace(f'<g fill="{fill}">', f'<g fill="{fill}" stroke="{cor_afina}" stroke-width="{afina}" stroke-linejoin="round">')
    k = g.rindex('<text style="'); g = g[:k] + g[k:].replace('<text style="', f'<text fill="{ano_fill}" stroke-width="{min(afina,6)}" style="', 1)
    h = h[:i0] + g + h[i1:]
    return h.replace("<defs>", "<defs>" + filtro).replace("<g id=g>", "<g filter='url(#imp)'><g id=g>").replace("</svg><script>", "</g></svg><script>")

nobg = lambda h: re.sub(r"background:radial-gradient\([^;}]*\)", "background:transparent", h).replace("background:#0A0A0C", "background:transparent")
hA = groovy(LL, B, U, 0, B, LL)                        # G06
lf, ff, of = copy.deepcopy(g.V[40])
for x in lf: x["cor"] = LL
of = dict(of); of["anel"] = B; of["ls"] = .035
hAf = g.svg(lf, ff, **of)
hCc = (P / "C-costas.html").read_text() if (P / "C-costas.html").exists() else None
hCf = (P / "C-frente.html").read_text()
src = open(AQ / "previas_v3.py").read(); i = src.index('FFc = '); j = src.index('hF = o3.frente')
ns = {"A0": A0, "L": L}; import opcao3_capelo as cap; ns["cap"] = cap; exec(src[i:j], ns); hCc = ns["hC"]
render([("A-costas", nobg(hA)), ("A-frente", nobg(hAf)), ("C-costas", nobg(hCc)), ("C-frente", nobg(hCf))], T)
render([("A-costas-10-desgastado", hA), ("A-frente-12", hAf), ("C-costas-20", hCc), ("C-frente-19", hCf)], AQ)
# B: costas com '27 aprovada
b = Image.open(P / "bolha30/B04-escolhida-transparente.png").convert("RGBA")
out = Image.new("RGBA", (1500, 1800), (0, 0, 0, 0)); k = min(1180 / b.width, 1400 / b.height); b2 = b.resize((int(b.width * k), int(b.height * k)), Image.LANCZOS)
out.alpha_composite(b2, ((1500 - b2.width) // 2, (1800 - b2.height) // 2)); out.save(T / "B-costas.png")
H, W = 1800, 1500; yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W * .5) / (W * .6)) ** 2 + ((yy - H * .45) / (H * .45)) ** 2); t = np.clip(d / .72, 0, 1)[..., None]
bg = Image.fromarray((np.array([0x1E, 0x12, 0x29]) * (1 - t) + np.array([10, 10, 12]) * t).astype(np.uint8)).convert("RGBA"); bg.alpha_composite(out); bg.convert("RGB").save(AQ / "B-costas-6.png")
print("ok")
