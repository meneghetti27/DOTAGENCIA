"""Combinação A: costas = arte 10 alinhada (Ter/cei/rão centralizado, reto), 2027 menor em lilás (cor do 2027 da frente), textura gasta."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
import opcao2_wavy as w, opcao2_wavy_e as e
from opcao2_motor import render, L
from pathlib import Path
l, f, o = w.V[30]
ls = e.esc(0, "2027", 130, arcos=(0, 0, 0), gap_y=300, ano_dx=0, ano_arco=0); ls[1]["px"] = 420; ls[1]["y"] += 85; ls[2]["y"] += 130; ls[-1]["y"] += 190
o = dict(o); o["giro"] = 0
h = w.svg(ls, f, **o)
i = h.rindex("2027</textPath>"); j = h.rindex('<text style="', 0, i)
h = h[:j] + h[j:i].replace('<text style="', '<text fill="' + L + '" style="', 1) + h[i:]
src = open(Path(__file__).parents[1] / 'opcao2_gscript.py').read(); a = src.index("    filtro = (")
filtro = eval(src[a + len("    filtro = "):src.index("\n    js = (", a)].strip(), {"seed": 7})
h = h.replace("<defs>", "<defs>" + filtro).replace("<g id=g>", "<g filter='url(#imp)'><g id=g>").replace("</svg><script>", "</g></svg><script>")
render([("A-costas-10-desgastado", h)], Path(__file__).parent.resolve())
