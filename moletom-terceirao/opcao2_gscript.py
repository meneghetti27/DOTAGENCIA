"""Opção 2 — estilo da ref "The Groovy Script": palavras sobrepostas em cores diferentes, todas dentro de UM bloco escuro
(contorno grosso + extrusão comum), textura de impresso (falhas de tinta + grão). 100 modelos G001..G100 -> folhas G1..G5.jpg"""
import math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from opcao2_motor import render, A, L, R, U, P, B
from opcao2_wavy import F
OUT = A / "opcao2/logo/gscript"
F = F | {"yellow": "script/yellowtail.woff2"}
def W(txt, px, cor, x=0, y=0, arco=0.0, fonte=None, rot=0):
    return dict(txt=txt, px=px, cor=cor, x=x, y=y, arco=arco, fonte=fonte, rot=rot)
def svg(palavras, fonte, bloco="#24142F", ang=40, ext=.17, borda=.10, anel=None, seed=3, ls=0, fundo=True):
    ff = "".join(f"@font-face{{font-family:{k};src:url('file://{A/'fontes'/v}')}}" for k, v in F.items())
    defs, txt = [], []
    for i, w in enumerate(palavras):
        larg = w["px"] * len(w["txt"]) * .62 * 1.8; pts = []
        for j in range(121):
            u = (j / 120 - .5) * 1.8; xx = larg * j / 120 - larg / 2
            yy = -w["arco"] * w["px"] * math.cos(math.pi * max(-1, min(1, u)))
            pts.append(f"{xx + w['x']:.1f},{yy + w['y']:.1f}")
        defs.append(f'<path id=p{i} d="M{" L".join(pts)}"/>')
        txt.append(f'<text style="font-family:{w["fonte"] or fonte};font-size:{w["px"]}px;letter-spacing:{ls if not w["txt"].isdigit() else 0}em" text-anchor=middle transform="rotate({w["rot"]} {w["x"]} {w["y"]})"><textPath href="#p{i}" startOffset="50%">{w["txt"]}</textPath></text>')
    tudo = "".join(txt); px = max(w["px"] for w in palavras); sw = borda * px * 2; n = int(ext * px)
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    cam = []
    if anel: cam.append(f'<g fill="{anel}" stroke="{anel}" stroke-width="{sw + px*.08}" stroke-linejoin=round>' + "".join(f'<g transform="translate({dx*k:.1f},{dy*k:.1f})">{tudo}</g>' for k in range(0, n + 1, 2)) + "</g>")
    cam.append(f'<g fill="{bloco}" stroke="{bloco}" stroke-width="{sw}" stroke-linejoin=round>' + "".join(f'<g transform="translate({dx*k:.1f},{dy*k:.1f})">{tudo}</g>' for k in range(0, n + 1, 2)) + "</g>")
    for i, w in enumerate(palavras):  # cada palavra com o próprio recheio, com fio escuro fino para separar quando sobrepõe
        cam.append(f'<g fill="{w["cor"]}" stroke="{bloco}" stroke-width="{px*.035}" paint-order="stroke" stroke-linejoin=round>{txt[i]}</g>')
    filtro = (f'<filter id=imp x="-10%" y="-10%" width="120%" height="120%">'
              f'<feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="4" seed="{seed}" result="n"/>'
              '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -16 0 0 0 12.1" result="m"/>'
              f'<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="1" seed="{seed+1}" result="f"/>'
              '<feColorMatrix in="f" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -8 0 0 0 6.6" result="fm"/>'
              '<feComposite in="m" in2="fm" operator="in" result="mm"/>'
              '<feComposite in="SourceGraphic" in2="mm" operator="in"/></filter>')
    js = ("document.fonts.ready.then(()=>setTimeout(()=>{const g=document.getElementById('g');const b=g.getBBox();const s=document.querySelector('svg');"
          "const m=70;s.setAttribute('viewBox',(b.x-m)+' '+(b.y-m)+' '+(b.width+2*m)+' '+(b.height+2*m));},250))")
    grao = ("<svg style='position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:overlay;opacity:.35'><filter id=gg><feTurbulence type=fractalNoise baseFrequency='.9' numOctaves='2'/>"
            "<feColorMatrix type=saturate values='0'/></filter><rect width='100%' height='100%' filter='url(#gg)'/></svg>")
    return (f"<!doctype html><html><head><meta charset=utf-8><style>{ff}body{{margin:0;width:1500px;height:1800px;overflow:hidden;background:{'radial-gradient(ellipse 60% 45% at 50% 45%,#1E1229 0%,#0A0A0C 72%)' if fundo else 'transparent'}}}"
            f"#a{{position:absolute;left:90px;top:180px;width:1320px;height:1440px}}</style></head><body><svg id=a><defs>{''.join(defs)}{filtro}</defs><g filter='url(#imp)'><g id=g>{''.join(cam)}</g></g></svg><script>{js}</script></body></html>")
def LAYS(c1, c2, c3):
    return [
     [W("Terceirão", 320, c1, arco=.07), W("2027", 210, c3, 260, 190, -.03)],
     [W("Ter", 230, c2, -190, -175), W("cei", 360, c1, 0, 0, .04), W("rão", 290, c3, 235, 205), W("2027", 140, c2, -200, 250, fonte="shrik")],
     [W("Terceirão", 320, c1, 0, 0, .1), W("2027", 160, c2, -420, -255, fonte="shrik", rot=-6)],
     [W("Tercei", 340, c1, 0, 0, .05), W("rão", 300, c3, 220, 205), W("2027", 150, c2, -380, -290, fonte="shrik", rot=-6)],
     [W("Terceirão", 320, c1, 0, 0, .15), W("2027", 210, c3, 0, 215, -.1, fonte="shrik")],
    ]
CORES = [(L, B, R), (B, L, R), (R, L, B), (L, R, B), (B, R, L)]
FONTES = ["brudy", "shrik", "shrik", "berk", "pacif", "lobster", "leck", "hmods", "damion", "yellow"]
BLOCOS = ["#3E2353", "#2E1A3D", "#4A2A63"]
V = []
for k in range(100):
    f = FONTES[k % 10]; lay = (k // 10) % 5; cor = CORES[(k + k // 10) % 5]; ls = LAYS(*cor)[lay]
    for w in ls:
        if w["txt"].isdigit() and not w["fonte"]: w["fonte"] = "shrik"
    V.append((ls, f, dict(bloco=BLOCOS[k % 3], ang=[40, 55, 30][k % 3], anel=([R, L, None, R, None][k % 5]), seed=k)))
def folhas(nomes, pref):
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    for s in range(0, len(nomes), 20):
        cv = Image.new("RGB", (2000, 1920), "#0A0A0C")
        for j, n in enumerate(nomes[s:s + 20]):
            im = Image.open(OUT / f"{n}.png").convert("RGB").resize((400, 480)); ImageDraw.Draw(im).text((10, 6), n, font=ft, fill="#FFD84D"); cv.paste(im, ((j % 5) * 400, (j // 5) * 480))
        cv.save(OUT / f"{pref}{s//20+1}.jpg", quality=88)
if __name__ == "__main__":
    nomes = [f"G{i+1:03d}" for i in range(100)]
    so = sys.argv[1:]
    render([(n, svg(l, f, **o)) for n, (l, f, o) in zip(nomes, V) if not so or n in so], OUT)
    if not so: folhas(nomes, "G")
