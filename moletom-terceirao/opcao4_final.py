"""Opção 4 — desenho completo limpo com as letras escolhidas (slackey, freckle-face) e vetores redesenhados:
coroa e capelo preenchidos com contorno escuro e sombra (mesmo acabamento das letras), estrelas cheias, risco de pincel."""
import sys, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
from opcao2_motor import render
A = Path(__file__).parent.resolve(); OUT = A / "opcao4/final"; OUT.mkdir(parents=True, exist_ok=True)
FONTS = {"slackey": "novas/slackey.woff2", "freckle": "novas/freckle-face.woff2"}
L, LL, MID, DK, SH = "#C9A8EC", "#EADCF9", "#9B74C4", "#24122F", "#5E3A80"
SW = 6
CROWN = (f'<path d="M14 90 L6 28 L38 56 L60 8 L82 56 L114 28 L106 90 Z" fill="{L}" stroke="{DK}" stroke-width="{SW}" stroke-linejoin="round"/>'
         f'<path d="M20 50 L36 64 L58 26" fill="none" stroke="{LL}" stroke-width="5" stroke-linecap="round" opacity=".9"/>'
         f'<rect x="12" y="72" width="96" height="20" rx="6" fill="{MID}" stroke="{DK}" stroke-width="{SW}"/>'
         f'<circle cx="38" cy="82" r="5" fill="{LL}" stroke="{DK}" stroke-width="3"/><circle cx="60" cy="82" r="6" fill="{LL}" stroke="{DK}" stroke-width="3"/><circle cx="82" cy="82" r="5" fill="{LL}" stroke="{DK}" stroke-width="3"/>'
         f'<circle cx="6" cy="24" r="8" fill="{LL}" stroke="{DK}" stroke-width="{SW-1}"/><circle cx="60" cy="6" r="8" fill="{LL}" stroke="{DK}" stroke-width="{SW-1}"/><circle cx="114" cy="24" r="8" fill="{LL}" stroke="{DK}" stroke-width="{SW-1}"/>')
CAP = (f'<path d="M26 40 L26 68 Q60 88 94 68 L94 40 Z" fill="{MID}" stroke="{DK}" stroke-width="{SW}" stroke-linejoin="round"/>'
       f'<path d="M60 4 L120 30 L60 56 L0 30 Z" fill="{L}" stroke="{DK}" stroke-width="{SW}" stroke-linejoin="round"/>'
       f'<path d="M14 30 L60 10" stroke="{LL}" stroke-width="5" stroke-linecap="round" opacity=".9"/>'
       f'<path d="M60 30 Q92 34 104 46 L104 74" fill="none" stroke="{DK}" stroke-width="5" stroke-linecap="round"/>'
       f'<ellipse cx="60" cy="30" rx="9" ry="5" fill="{LL}" stroke="{DK}" stroke-width="4"/>'
       f'<path d="M96 74 L112 74 L116 100 L92 100 Z" fill="{LL}" stroke="{DK}" stroke-width="4" stroke-linejoin="round"/>'
       f'<path d="M100 82 L99 100 M104 82 L104 100 M108 82 L109 100" stroke="{DK}" stroke-width="2"/>')
STAR = f'<path d="M0 -24 Q4 -4 24 0 Q4 4 0 24 Q-4 4 -24 0 Q-4 -4 0 -24 Z" fill="{L}" stroke="{DK}" stroke-width="4" stroke-linejoin="round"/>'
DOT = f'<circle r="6" fill="{L}" stroke="{DK}" stroke-width="3"/>'
SWOOSH = (f'<path d="M0 30 C120 6 320 -2 520 8 C340 10 150 22 14 42 Z" fill="{L}" stroke="{DK}" stroke-width="5" stroke-linejoin="round"/>'
          f'<path d="M120 52 C260 36 400 32 540 34 C410 40 270 50 130 62 Z" fill="{L}" stroke="{DK}" stroke-width="5" stroke-linejoin="round"/>')
DEFS = (f'<defs><pattern id="hatch" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">'
        f'<path d="M0 5 H22 M0 15 H22" stroke="{LL}" stroke-width="3.2" stroke-linecap="round" opacity=".55"/><path d="M0 10 H22" stroke="{MID}" stroke-width="2" opacity=".45"/></pattern>'
        '<filter id="wob" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>'
        '<filter id="wob2" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>'
        '<filter id="tinta" x="-5%" y="-5%" width="110%" height="110%">'
        '<feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="3" seed="4" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="4" xChannelSelector="R" yChannelSelector="G" result="d"/>'
        '<feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="4" seed="21" result="g1"/><feColorMatrix in="g1" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -16 12.6" result="falha"/>'
        '<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="1" seed="3" result="g2"/><feColorMatrix in="g2" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -9 7.9" result="poro"/>'
        '<feComposite in="falha" in2="poro" operator="in" result="m"/><feComposite in="d" in2="m" operator="in" result="gasto"/>'
        '<feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="1" seed="8" result="gr"/><feColorMatrix in="gr" type="saturate" values="0" result="gr2"/>'
        '<feComponentTransfer in="gr2" result="gr3"><feFuncR type="linear" slope=".35" intercept=".72"/><feFuncG type="linear" slope=".35" intercept=".72"/><feFuncB type="linear" slope=".35" intercept=".72"/></feComponentTransfer><feBlend in="gasto" in2="gr3" mode="multiply" result="b"/><feComposite in="b" in2="gasto" operator="in"/></filter></defs>')
def page(cfg):
    ff = "".join(f"@font-face{{font-family:{k};src:url('file://{A/'fontes'/v}')}}" for k, v in FONTS.items())
    lin = [("TERCEIRÃO", 0, 0)] if cfg["layout"] == "junto" else [("TER", -.16, 0), ("CEI", .02, 1), ("RÃO", .18, 2)]
    tx = "".join(f'<text data-l="{i}" text-anchor="middle">{t}</text>' for i, (t, dx, r) in enumerate(lin))
    ano = '<text id="anot" text-anchor="middle">2027</text>'
    def word(extra=""):
        return (f'<g class="sh" transform="translate(9,11)" fill="{SH}" stroke="{SH}" stroke-width="16" stroke-linejoin="round">{tx}</g>'
                f'<g class="ol" fill="{DK}" stroke="{DK}" stroke-width="16" stroke-linejoin="round">{tx}</g>'
                f'<g class="ol2" fill="none" stroke="{DK}" stroke-width="5" stroke-linejoin="round" transform="translate(-4,3)" filter="url(#wob2)">{tx}</g>'
                f'<g class="fi" fill="{L}">{tx}</g>'
                f'<g class="hat" fill="url(#hatch)">{tx}</g>'
                f'<g class="hl" fill="none" stroke="{LL}" stroke-width="4" stroke-dasharray="60 30 14 30" opacity=".85" transform="translate(-5,-5)" filter="url(#wob2)">{tx}</g>')
    els = "".join(f'<g class="el" id="{n}">{s}</g>' for n, s in [("crown", CROWN), ("cap", CAP), ("swoosh", SWOOSH)]) + \
          "".join(f'<g class="el sp" data-i="{i}">{STAR}</g>' for i in range(5)) + "".join(f'<g class="el dt" data-i="{i}">{DOT}</g>' for i in range(4))
    shadow_els = els.replace(f'fill="{L}"', f'fill="{SH}"').replace(f'fill="{LL}"', f'fill="{SH}"').replace(f'fill="{MID}"', f'fill="{SH}"').replace(f'stroke="{DK}"', f'stroke="{SH}"').replace(f'stroke="{LL}"', f'stroke="{SH}"').replace('id="', 'data-x="')
    anog = (f'<g id="ano"><g transform="translate(7,9)" fill="{SH}" stroke="{SH}" stroke-width="12" stroke-linejoin="round">{ano}</g>'
            f'<g fill="{DK}" stroke="{DK}" stroke-width="12" stroke-linejoin="round">{ano}</g><g fill="{L}">{ano}</g></g>')
    svg = (f'<svg id=s xmlns="http://www.w3.org/2000/svg">{DEFS}<g id=all filter="' + ('url(#tinta)' if cfg.get('acab') else 'none') + '"><g id=elsh transform="translate(8,10)">{shadow_els}</g>'
           f'<g id=word>{word()}</g>{anog}<g id=els>{els}</g></g></svg>')
    js = "const C=" + json.dumps(cfg) + ";const LIN=" + json.dumps(lin) + r""";
document.fonts.ready.then(()=>setTimeout(()=>{
 const px=C.px; document.querySelectorAll('#word text,#ano text').forEach(t=>{t.style.fontFamily=C.font;});
 document.querySelectorAll('#word text').forEach(t=>{t.style.fontSize=px+'px';const L=LIN[+t.dataset.l];t.setAttribute('x',L[1]*px*2.2);t.setAttribute('y',L[2]*px*C.lh);});
 const bb=document.querySelector('#word .fi').getBBox();const W=bb.width,H=bb.height,x0=bb.x,y0=bb.y;
 const tr=(e,x,y,s,r)=>e.setAttribute('transform',`translate(${x},${y}) rotate(${r}) scale(${s})`);
 const place=(sel,p,base)=>document.querySelectorAll(sel).forEach(e=>tr(e,x0+W*p[0]-base*p[2]/2,y0+H*p[1],p[2],p[3]));
 const E=C.el; const k=px/100;
 [['#crown','[data-x="crown"]',E.crown,120],['#cap','[data-x="cap"]',E.cap,120],['#swoosh','[data-x="swoosh"]',E.sw,540]].forEach(([a,b,p,bw])=>{
   const s=(a==='#swoosh'?W/540*p[2]:k*p[2]);const q=[p[0],p[1],s,p[3]];place(a,q,bw);place(b,q,bw);});
 ['.sp','.dt'].forEach(cl=>document.querySelectorAll(cl).forEach(e=>{const i=+e.dataset.i;const p=(cl==='.sp'?E.sp:E.dt)[i];if(!p){e.style.display='none';return;}tr(e,x0+W*p[0],y0+H*p[1],k*p[2]/1.6,0);}));
 document.querySelectorAll('#ano text').forEach(t=>t.style.fontSize=(px*E.ano[2])+'px');
 document.getElementById('ano').setAttribute('transform',`translate(${x0+W*E.ano[0]},${y0+H*E.ano[1]}) rotate(${E.ano[3]})`);
 const s=document.getElementById('s');const a=document.getElementById('all').getBBox();const m=60;s.setAttribute('viewBox',`${a.x-m} ${a.y-m} ${a.width+2*m} ${a.height+2*m}`);
},250));"""
    bg = "radial-gradient(ellipse 62% 48% at 50% 46%,#24152F 0%,#0A0A0C 74%)" if cfg.get("fundo", True) else "transparent"
    return (f"<!doctype html><html><head><meta charset=utf-8><style>{ff}body{{margin:0;width:1500px;height:1800px;background:{bg}}}"
            f"#s{{position:absolute;left:100px;top:200px;width:1300px;height:1400px}}</style></head><body>{svg}<script>{js}</script></body></html>")
# posições: (x rel, y rel, escala, giro)
J = [dict(crown=(.10, -.70, 1.15, -16), cap=(1.0, -.95, 1.1, 16), sw=(.5, 1.06, .95, -3), ano=(.70, 1.80, .45, -5),
          sp=[(-.04, .1, 1), (1.04, .2, .8), (.5, -.35, .7), (1.02, 1.3, .9), (-.02, 1.4, .7)], dt=[(.3, -.25, 1), (.75, -.3, .8), (.15, 1.55, .8), (1.06, .75, .8)]),
     dict(crown=(.5, -.92, 1.25, 0), cap=(1.1, -.80, 1.0, 22), sw=(.5, 1.08, 1.0, -2), ano=(.5, 1.85, .5, -4),
          sp=[(.08, -.3, .9), (1.05, .1, .8), (-.05, .6, 1), (1.03, 1.2, .8), (.25, 1.55, .6)], dt=[(.32, -.4, .8), (.7, -.45, .8), (-.03, 1.2, .8), (.85, 1.6, .7)])]
S = [dict(crown=(.13, -.20, 1.05, -16), cap=(.88, -.16, 1.0, 16), sw=(.52, 1.0, 1.0, -4), ano=(.70, 1.17, .5, -6),
          sp=[(-.08, .40, 1), (1.05, .30, .8), (1.0, .72, .9), (-.06, .86, .7), None], dt=[(.42, -.1, .8), (1.02, .05, .7), (-.04, .62, .7), None]),
     dict(crown=(.24, -.22, 1.0, -8), cap=(1.02, -.06, .85, 20), sw=(.48, 1.0, 1.0, -3), ano=(.32, 1.24, .5, -6),
          sp=[(-.08, .30, 1), (.95, -.08, .8), (1.05, .78, .9), (-.06, .85, .7), None], dt=[(.6, -.12, .8), (1.0, .55, .7), (-.04, .6, .7), None])]
V = []
for f in ("slackey", "freckle"):
    for j in J: V.append(dict(font=f, layout="junto", px=230, lh=0, el=j))
    for e in S: V.append(dict(font=f, layout="silabas", px=290, lh=1.02, el=e))
if __name__ == "__main__":
    render([(f"F{i+1:02d}", page(dict(c, acab=True))) for i, c in enumerate(V)], OUT)
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26); cols = 4
    cv = Image.new("RGB", (cols * 500, 2 * 600), (10, 10, 12))
    for j, c in enumerate(V):
        im = Image.open(OUT / f"F{j+1:02d}.png").convert("RGB").crop((100, 150, 1400, 1650)).resize((500, 577))
        c2 = Image.new("RGB", (500, 600), (10, 10, 12)); c2.paste(im, (0, 23)); ImageDraw.Draw(c2).text((8, 4), f"F{j+1:02d} {c['font']} · {c['layout']}", font=ft, fill="#FFD84D"); cv.paste(c2, ((j % cols) * 500, (j // cols) * 600))
    cv.save(OUT / "folha.jpg", quality=90)
