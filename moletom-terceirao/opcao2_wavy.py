"""Opção 2 — letra script groovy anos 70 em ONDA (dono mandou ref de stickers 'Discover/Groovy/Funky': 'quero mais groovy, waaavy').
Texto em SVG textPath sobre curva senoidal (as letras cursivas continuam ligadas), sombra sólida deslocada como na ref.
-> opcao2/logo/wavy/D01..D40 + D1.jpg, D2.jpg"""
import math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from opcao2_motor import render, A, L, R, U, P, B
OUT = A / "opcao2/logo/wavy"
F = {"brudy": "groovy/brudy_retro.otf", "magic": "groovy/magic_retro.ttf", "shrik": "groovy/g_shrikhand.ttf", "rwave": "groovy/retrowave.otf",
     "hmods": "groovy/hippie_mods.otf", "pacif": "script/pacifico.woff2", "lobster": "script/lobster.woff2", "leck": "script/leckerli-one.woff2",
     "berk": "script/berkshire-swash.woff2", "damion": "script/damion.woff2"}
K = "#0A0A0C"
def linha(txt, px, amp=.12, per=1.0, fase=0.0, arco=0.0, y=0, x=0, fonte=None):
    return dict(txt=txt, px=px, amp=amp, per=per, fase=fase, arco=arco, y=y, x=x, fonte=fonte)
def svg(linhas, fonte, fill=L, sombra=U, n=None, ang=45, contorno=None, cw=0, gap=None, giro=-6):
    ff = "".join(f"@font-face{{font-family:{k};src:url('file://{A/'fontes'/v}')}}" for k, v in F.items())
    defs, uses = [], []
    for i, l in enumerate(linhas):
        w = l["px"] * len(l["txt"]) * .62 * 1.8; pts = []
        for j in range(201):
            u = j / 200; xx = -w / 2 + w * u; v = (u - .5) * 1.8  # v em "larguras do texto"
            vv = (u - .5) * 1.8; yy = -l["arco"] * l["px"] * math.cos(math.pi * max(-1, min(1, vv))) + l["amp"] * l["px"] * math.sin(2 * math.pi * l["per"] * vv + l["fase"])
            pts.append(f"{xx + l['x']:.1f},{yy + l['y']:.1f}")
        defs.append(f'<path id=p{i} d="M{" L".join(pts)}"/>')
        uses.append(f'<text style="font-family:{l["fonte"] or fonte};font-size:{l["px"]}px" text-anchor=middle><textPath href="#p{i}" startOffset="50%">{l["txt"]}</textPath></text>')
    txt = "".join(uses)
    px = max(l["px"] for l in linhas); n = n or int(px * .15)
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    camadas = []
    sw = cw * 2
    if gap:  # anel de outra cor em volta da letra + sombra (efeito adesivo da ref)
        camadas.append(f'<g fill="{gap[0]}" stroke="{gap[0]}" stroke-width="{gap[1]*2+sw}" stroke-linejoin=round>' + "".join(f'<g transform="translate({dx*k:.1f},{dy*k:.1f})">{txt}</g>' for k in range(0, n + 1, 2)) + "</g>")
    camadas.append(f'<g fill="{sombra}" stroke="{sombra}" stroke-width="{sw}" stroke-linejoin=round>' + "".join(f'<g transform="translate({dx*k:.1f},{dy*k:.1f})">{txt}</g>' for k in range(1, n + 1)) + "</g>")
    if contorno: camadas.append(f'<g fill="{contorno}" stroke="{contorno}" stroke-width="{sw}" stroke-linejoin=round>{txt}</g>')
    camadas.append(f'<g fill="{fill}">{txt}</g>')
    js = ("document.fonts.ready.then(()=>setTimeout(()=>{const g=document.getElementById('g');const b=g.getBBox();const s=document.querySelector('svg');"
          "const m=60;s.setAttribute('viewBox',(b.x-m)+' '+(b.y-m)+' '+(b.width+2*m)+' '+(b.height+2*m));},200))")
    return (f"<!doctype html><html><head><meta charset=utf-8><style>{ff}body{{margin:0;width:1500px;height:1800px;background:radial-gradient(ellipse 60% 45% at 50% 45%,#1E1229 0%,#0A0A0C 72%)}}"
            f"svg{{transform:rotate({giro}deg);position:absolute;left:110px;top:200px;width:1280px;height:1400px}}</style></head><body><svg><defs>{''.join(defs)}</defs><g id=g>{''.join(camadas)}</g></svg><script>{js}</script></body></html>")
def LAY(k):
    W = lambda t, px, arco=.12, amp=.05, per=2, fase=0, y=0, x=0: linha(t, px, 0 if len(t) <= 4 else amp, per, fase, arco * (.5 if len(t) <= 4 else 1), y * (1.25 if px >= 320 and len(t) <= 3 else 1), x, fonte=("shrik" if t[-1].isdigit() else None))
    return [
     [W("Terceirão", 300, .14, .05), W("2027", 210, -.1, .04, y=250, x=120)],
     [W("Ter", 320, .06, .04, y=0, x=-90), W("cei", 320, .06, .04, 2, 1, y=215, x=20), W("rão", 320, .06, .04, 2, 2, y=430, x=110), W("2027", 170, -.08, .03, y=770, x=170)],
     [W("Tercei", 320, .12, .05), W("rão", 340, .1, .05, 2, 1.5, y=240, x=150), W("2027", 170, -.1, .04, y=440, x=-110)],
     [W("Terceirão", 300, .2, .03), W("2027", 230, -.16, .03, y=250)],
     [W("2027", 170, .12, .03, y=-300, x=-160), W("Terceirão", 300, .1, .07, 2.5)],
     [W("Terceirão", 300, -.1, .08, 2.5), W("2027", 220, -.14, .05, y=240, x=180)],
     [W("Ter", 340, .05, .04, y=0, x=-120), W("cei", 340, .05, .04, 2, 1, y=225, x=0), W("rão", 340, .05, .04, 2, 2, y=450, x=120), W("‘27", 260, -.1, .03, y=860, x=190)],
     [W("Terceirão", 300, .26, .03), W("2027", 230, .1, .04, y=230)],
    ][k % 8]
FT = ["brudy", "magic", "shrik", "berk", "hmods", "leck", "brudy", "magic", "pacif", "lobster"]
CORES = [(L, U, None, None), (L, U, None, (R, 10)), (B, R, None, None), (R, U, L, None), (L, R, U, None), (B, U, None, (R, 12)), (R, U, None, (L, 8)), (L, P, None, None)]
V = []
for k in range(40):
    f = FT[k % len(FT)]; fill, sh, ct, gap = CORES[(k * 3 + k // 10) % len(CORES)]
    V.append((LAY(k + k // 10), f, dict(fill=fill, sombra=sh, contorno=ct, cw=(5 if ct else 0), gap=gap, ang=[45, 60, 35, 50][k % 4])))
if __name__ == "__main__":
    so = sys.argv[1:]
    render([(f"D{i+1:02d}", svg(l, f, **o)) for i, (l, f, o) in enumerate(V) if not so or f"D{i+1:02d}" in so], OUT)
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    for h, ini in (("D1.jpg", 0), ("D2.jpg", 20)):
        cv = Image.new("RGB", (2000, 1920), K)
        for j in range(20):
            n = f"D{ini+j+1:02d}"; p = OUT / f"{n}.png"
            if not p.exists(): continue
            im = Image.open(p).convert("RGB").resize((400, 480)); ImageDraw.Draw(im).text((10, 6), n, font=ft, fill="#FFD84D"); cv.paste(im, ((j % 5) * 400, (j // 5) * 480))
        cv.save(OUT / h, quality=88)
