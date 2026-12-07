"""Alterações da cliente (04/12): A mais fino + lilás com borda branca; B com '27' pequeno embaixo; C costas só Terceirão/2027 reto
na fonte da logo redonda (Satisfy) + desenho. -> final-escolhas/transparentes/ e versões com fundo em final-escolhas/"""
import sys, re, copy; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from pathlib import Path
from PIL import Image
from opcao2_motor import render, L, B as BRANCO
import opcao2_wavy as w, opcao2_wavy_e as e, opcao2_gscript as g, opcao3_30 as o3, opcao3_capelo as cap
import opcao2_letra as ol, opcao2_logo as lg
AQ = Path(__file__).parent.resolve(); T = AQ / "transparentes"; A0 = AQ.parent
nobg = lambda h: re.sub(r"background:radial-gradient\([^;}]*\)", "background:transparent", h).replace("background:#0A0A0C", "background:transparent")
THIN = '<filter id="fino"><feMorphology operator="erode" radius="{r}"/></filter>'
src = open(A0 / 'opcao2_gscript.py').read(); a = src.index("    filtro = (")
filtro = eval(src[a + len("    filtro = "):src.index("\n    js = (", a)].strip(), {"seed": 7})
# ---------- A costas: arte 10, P08, mais fina, lilás com borda branca
l, f, o = w.V[30]
ls = e.esc(0, "2027", 100, arcos=(0, 0, 0), gap_y=300, ano_dx=0, ano_arco=0)
ls[1]["px"] = 420; ls[1]["y"] += 25; ls[2]["y"] += 20
ls[-1].update(x=0, y=760, px=100, arco=-.15)            # posição P08 aprovada
o = dict(o); o.update(giro=0, fill=L, gap=(BRANCO, 4))
hA = w.svg(ls, f, **o)
# afina: borda branca pintada POR CIMA da letra lilás (come a borda por dentro) -> letra lilás mais fina com contorno branco
i0 = hA.index(f'<g fill="{L}">'); i1 = hA.index("</g>", i0)
grp = hA[i0:i1].replace(f'<g fill="{L}">', f'<g fill="{L}" stroke="{BRANCO}" stroke-width="16" stroke-linejoin="round">').replace('<text style="font-family:shrik', '<text stroke-width="6" style="font-family:shrik')
hA = hA[:i0] + grp + hA[i1:]
hA = hA.replace("<defs>", "<defs>" + filtro).replace("<g id=g>", "<g filter='url(#imp)'><g id=g>").replace("</svg><script>", "</g></svg><script>")
# ---------- A frente: Terceirão 2027 (groovy 02), mesmo tratamento
lf, ff_, of = copy.deepcopy(g.V[40])
for x in lf: x["cor"] = L
of = dict(of); of["anel"] = BRANCO; of["ls"] = .045   # mesmo espaçamento aprovado na versão anterior
hAf = g.svg(lf, ff_, **of)
hAf = re.sub(r'<g fill="#E4CFF7" stroke="[^"]+" stroke-width="([0-9.]+)" paint-order="stroke"', lambda m: f'<g fill="#E4CFF7" stroke="{BRANCO}" stroke-width="{float(m.group(1))*1.3:.1f}"', hAf)
# ---------- C costas: Terceirão / 2027 reto na Satisfy (fonte da logo redonda), grossura mantida, só o desenho embaixo
FFc = f"@font-face{{font-family:S;src:url('file://{A0}/fontes/script/satisfy.woff2')}}"
hC = (f"<!doctype html><html><head><meta charset=utf-8><style>{FFc}body{{margin:0;width:1500px;height:1800px;background:radial-gradient(ellipse 60% 45% at 50% 45%,#1E1229 0%,#0A0A0C 72%);color:{L}}}"
      f"#b{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);text-align:center;width:1300px}}"
      f".t{{font-family:S;font-size:290px;line-height:1;-webkit-text-stroke:15px {L}}} .y{{font-family:S;font-size:190px;line-height:1;margin-top:-6px;-webkit-text-stroke:10px {L}}}</style></head>"
      f"<body><div id=b><div class=t>Terceirão</div><div class=y>2027</div><div style='margin-top:40px'>{cap.capelo(L, '#0A0A0C').replace('width=\"560\"', 'width=\"600\"')}</div></div></body></html>")
render([("A-costas", nobg(hA)), ("A-frente", nobg(hAf)), ("C-costas", nobg(hC))], T)
render([("A-costas-10-desgastado", hA), ("A-frente-12", hAf), ("C-costas-20", hC)], AQ)
# ---------- B costas: TER CEI RÃO + '27' pequeno embaixo, no mesmo estilo do logo
logo = Image.open(A0 / "opcao2/logo/separados/logo-20-transparente.png").convert("RGBA"); logo = logo.crop(logo.getbbox())
n27 = Image.open(A0 / "final/simbolo/simbolo-27-roxo.png").convert("RGBA")   # o 27 do primeiro design
n27 = n27.crop(n27.getbbox())
wl = int(logo.width * .34); n27 = n27.resize((wl, int(n27.height * wl / n27.width)), Image.LANCZOS)
can = Image.new("RGBA", (logo.width + 40, logo.height + n27.height), (0, 0, 0, 0)); can.alpha_composite(logo, (20, 0))
can.alpha_composite(n27, (20 + logo.width // 2 - wl // 2 + int(logo.width * .04), logo.height - int(n27.height * .18)))
out = Image.new("RGBA", (1500, 1800), (0, 0, 0, 0)); k = min(1180 / can.width, 1400 / can.height); can = can.resize((int(can.width * k), int(can.height * k)), Image.LANCZOS)
out.alpha_composite(can, ((1500 - can.width) // 2, (1800 - can.height) // 2)); out.save(T / "B-costas.png")
print("ok")
