"""Opção 4 v3 — copiando a LINGUAGEM das refs: 1 cor só (lilás) sobre preto, sem contorno escuro e sem sombra,
letra bolha preenchida com rabisco de giz (traços curtos escuros por dentro), borda áspera, linha tracejada por fora,
desenhos em traço simples de pincel (coroa, capelo, estrelas, risco zigue-zague), textura de spray/giz em tudo."""
import sys, json, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
from opcao2_motor import render
A = Path(__file__).parent.resolve(); OUT = A / "opcao4/ref"; OUT.mkdir(parents=True, exist_ok=True)
FONTS = {"slackey": "novas/slackey.woff2", "freckle": "novas/freckle-face.woff2", "marker": "permanent-marker.ttf", "chewy": "novas/chewy.woff2", "masa": "groovy/masa_groovy.ttf"}
C = "#B992E6"   # lilás (uma cor só)
BG = "#0B0A0D"
def scribble_tile(seed=1, n=170, size=260):
    r = random.Random(seed); out = []
    for _ in range(n):
        x, y = r.uniform(0, size), r.uniform(0, size); a = r.uniform(-.9, -.4) if r.random() < .7 else r.uniform(.3, .9)
        L = r.uniform(14, 40); import math
        x2, y2 = x + L * math.cos(a), y + L * math.sin(a); cx, cy = (x + x2) / 2 + r.uniform(-3, 3), (y + y2) / 2 + r.uniform(-3, 3)
        out.append(f'<path d="M{x:.1f} {y:.1f} Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}" stroke="{'#6B4796' if r.random() < .75 else '#E6D6F7'}" stroke-width="{r.uniform(1.6, 3.2):.1f}" opacity="{r.uniform(.45, .85):.2f}" stroke-linecap="round" fill="none"/>')
    return f'<pattern id="scr" width="{size}" height="{size}" patternUnits="userSpaceOnUse"><rect width="{size}" height="{size}" fill="{C}"/>{"".join(out)}</pattern>'
FILTERS = ('<filter id="rough" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>'
           '<filter id="wob" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="6" xChannelSelector="R" yChannelSelector="G"/></filter>'
           '<filter id="chalk" x="-5%" y="-5%" width="110%" height="110%">'
           '<feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="11" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -6 5.4" result="m"/>'
           '<feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="3" seed="5" result="n2"/><feColorMatrix in="n2" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -9 8.7" result="m2"/>'
           '<feComposite in="m" in2="m2" operator="in" result="mm"/><feComposite in="SourceGraphic" in2="mm" operator="in"/></filter>'
           '<filter id="spray" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9" result="b"/>'
           '<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="1" seed="2" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -4 2.6" result="m"/>'
           '<feComposite in="b" in2="m" operator="in"/></filter>')
def brush(d, w=7, extra=""):
    return f'<path d="{d}" fill="none" stroke="{C}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
CROWN = brush("M10 86 L4 30 L34 58 L56 10 L78 58 L108 30 L102 86 Z", 8) + brush("M12 72 L100 72", 6) + brush("M44 0 L40 -16 M62 -2 L70 -18 M78 4 L92 -6", 6)
CAP = brush("M60 8 L118 30 L60 52 L2 30 Z", 7) + brush("M28 42 L28 66 Q60 80 92 66 L92 42", 7) + brush("M60 30 Q94 34 104 46 L104 78", 5) + brush("M98 78 L110 78 L113 96 L95 96 Z", 5)
SPARK = brush("M0 -22 Q3 -3 22 0 Q3 3 0 22 Q-3 3 -22 0 Q-3 -3 0 -22 Z", 5)
SWOOSH = brush("M0 30 Q160 0 470 4 L120 40 Q340 34 560 26", 14)
def page(cfg, fundo=True):
    ff = "".join(f"@font-face{{font-family:{k};src:url('file://{A/'fontes'/v}')}}" for k, v in FONTS.items())
    lin = [("TERCEIRÃO", 0, 0)] if cfg["layout"] == "junto" else [("TER", -.14, 0), ("CEI", .03, 1), ("RÃO", .17, 2)]
    rr = random.Random(cfg.get("seed", 1))
    def jit(t):
        rots = " ".join(f"{rr.uniform(-7, 7):.1f}" for _ in t); dys = []; prev = 0
        for _ in t:
            v = rr.uniform(-.06, .06) * cfg["px"]; dys.append(f"{v - prev:.1f}"); prev = v
        return f'rotate="{rots}" dy="{" ".join(dys)}" letter-spacing="{cfg.get("ls", .015)}em"'
    tx = "".join(f'<text data-l="{i}" text-anchor="middle" transform="scale(1 {cfg.get("sy", 1)})" {jit(t)}>{t}</text>' for i, (t, dx, r) in enumerate(lin))
    word = (f'<g fill="none" stroke="{C}" stroke-width="26" stroke-linejoin="round" filter="url(#wob)" opacity=".85">{tx}</g>'
            f'<g fill="{BG}" stroke="{BG}" stroke-width="20" stroke-linejoin="round">{tx}</g>'
            f'<g id=fi fill="url(#scr)" stroke="#241530" stroke-width="6" stroke-linejoin="round" filter="url(#rough)">{tx}</g>'
            f'<g fill="none" stroke="#3C2456" stroke-width="2.6" stroke-dasharray="9 8" opacity=".8" filter="url(#wob)" transform="translate(-3,-2)">{tx}</g>')
    els = (f'<g id="crown">{CROWN}</g><g id="cap">{CAP}</g><g id="swoosh">{SWOOSH}</g>'
           + "".join(f'<g class="sp" data-i="{i}">{SPARK}</g>' for i in range(5))
           + f'<text id="ano" text-anchor="middle" fill="{C}">2027</text>')
    svg = (f'<svg id=s xmlns="http://www.w3.org/2000/svg"><defs>{scribble_tile(cfg.get("seed",1))}{FILTERS}</defs>'
           f'<g id=all filter="url(#chalk)"><g id=halo fill="{C}" opacity=".32" filter="url(#spray)">{tx.replace("<text ", "<text class=h ")}</g>'
           f'<g id=word>{word}</g><g id=els filter="url(#rough)">{els}</g></g></svg>')
    js = "const C=" + json.dumps(cfg) + ";const LIN=" + json.dumps(lin) + r""";
document.fonts.ready.then(()=>setTimeout(()=>{
 const px=C.px;document.querySelectorAll('#word text,#halo text').forEach(t=>{t.style.fontFamily=C.font;t.style.fontSize=px+'px';const L=LIN[+t.dataset.l];t.setAttribute('x',L[1]*px*2.2);t.setAttribute('y',L[2]*px*C.lh);});
 const bb=document.querySelector('#fi').getBBox();const W=bb.width,H=bb.height,x0=bb.x,y0=bb.y,k=px/100,E=C.el;
 const tr=(id,p,bw)=>{const e=document.getElementById(id);const s=id==='swoosh'?W/560*p[2]:k*p[2];e.setAttribute('transform',`translate(${x0+W*p[0]-bw*s/2},${y0+H*p[1]}) rotate(${p[3]}) scale(${s})`);};
 tr('crown',E.crown,110);tr('cap',E.cap,120);tr('swoosh',E.sw,560);
 document.querySelectorAll('.sp').forEach(e=>{const p=E.sp[+e.dataset.i];if(!p){e.style.display='none';return;}e.setAttribute('transform',`translate(${x0+W*p[0]},${y0+H*p[1]}) scale(${k*p[2]/1.4})`);});
 const a=document.getElementById('ano');a.style.fontFamily=C.anofont||'marker';a.style.fontSize=(px*E.ano[2])+'px';a.setAttribute('transform',`translate(${x0+W*E.ano[0]},${y0+H*E.ano[1]}) rotate(${E.ano[3]})`);
 const s=document.getElementById('s');const b=document.getElementById('all').getBBox();const m=70;s.setAttribute('viewBox',`${b.x-m} ${b.y-m} ${b.width+2*m} ${b.height+2*m}`);
},250));"""
    bg = BG if fundo else "transparent"
    return (f"<!doctype html><html><head><meta charset=utf-8><style>{ff}body{{margin:0;width:1500px;height:1800px;background:{bg}}}"
            f"#s{{position:absolute;left:100px;top:200px;width:1300px;height:1400px}}</style></head><body>{svg}<script>{js}</script></body></html>")
EJ = dict(crown=(.08, -.42, .8, -16), cap=(.92, -.52, .85, 14), sw=(.47, 1.0, .92, -3), ano=(.86, 1.55, .5, -8),
          sp=[(-.05, .15, 1), (.42, -.42, .7), (1.05, .25, .8), (.18, 1.6, .9), (.55, 1.8, .7)])
ES = dict(crown=(.12, -.15, .75, -14), cap=(.88, -.11, .78, 14), sw=(.50, .99, 1.0, -4), ano=(.80, 1.15, .42, -8),
          sp=[(-.08, .40, 1), (1.05, .30, .8), (1.02, .70, .9), (-.06, .86, .7), None])
V = []
for f, sy in (("slackey", 1.22), ("freckle", 1.12), ("chewy", 1.15), ("masa", 1.2)):
    V.append(dict(font=f, layout="junto", px=230, lh=0, el=EJ, seed=3, sy=sy))
    V.append(dict(font=f, layout="silabas", px=290, lh=1.08, el=ES, seed=5, sy=sy))
if __name__ == "__main__":
    render([(f"R{i+1:02d}", page(c)) for i, c in enumerate(V)], OUT)
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
    cv = Image.new("RGB", (4 * 500, 1200), (10, 10, 12))
    for j, c in enumerate(V):
        im = Image.open(OUT / f"R{j+1:02d}.png").convert("RGB").crop((100, 150, 1400, 1650)).resize((500, 577)); c2 = Image.new("RGB", (500, 600), (10, 10, 12)); c2.paste(im, (0, 23))
        ImageDraw.Draw(c2).text((8, 4), f"R{j+1:02d} {c['font']} · {c['layout']}", font=ft, fill="#FFD84D"); cv.paste(c2, ((j % 4) * 500, (j // 4) * 600))
    cv.save(OUT / "folha.jpg", quality=90)
