"""Opção 4 (última versão, 14/12): ref moletom 'TERCEIRÃO'/'SENIORS' rabiscado. Só inspiração.
Lilás com luz, tudo com traço tremido de mão (feTurbulence+feDisplacementMap), preenchimento em hachura,
coroa e capelo no mesmo traço, 2027 integrado ao risco. Duas montagens: palavra junta e sílabas.
-> opcao4/<nome>.png (fundo) e -transparente.png"""
import sys, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
from opcao2_motor import render
A = Path(__file__).parent.resolve(); OUT = A / "opcao4"; OUT.mkdir(exist_ok=True)
FONTS = {"masa": "groovy/masa_groovy.ttf", "street": "dafont/street_shade.ttf", "fortune": "dafont/super_fortune.ttf", "funky": "dafont/funky_star.ttf"}
LIL, LUZ, ROX, ESC = "#C9A8EC", "#EFE3FB", "#8B5FB0", "#241330"
CROWN = '<path d="M10 82 L4 22 L30 50 L50 6 L70 50 L96 22 L90 82 Z"/><path d="M12 70 L88 70" fill="none"/><circle cx="4" cy="20" r="5"/><circle cx="50" cy="4" r="5"/><circle cx="96" cy="20" r="5"/>'
CAP = ('<path d="M50 8 L100 30 L50 52 L0 30 Z"/><path d="M22 41 L22 64 Q50 78 78 64 L78 41" fill="none"/>'
       '<path d="M50 30 Q78 34 88 46 L88 72" fill="none"/><path d="M83 72 L93 72 L96 90 L80 90 Z"/><path d="M84 90 L84 97 M88 90 L88 98 M92 90 L92 97" fill="none"/>')
SPARK = '<path d="M0 -22 Q3 -3 22 0 Q3 3 0 22 Q-3 3 -22 0 Q-3 -3 0 -22 Z"/>'
def rough(i, f=.035, s=6): return (f'<filter id="r{i}" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="{f}" numOctaves="2" seed="{i*7+3}"/>'
                                  f'<feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>')
def page(cfg, fundo=True):
    ff = "".join(f"@font-face{{font-family:{k};src:url('file://{A/'fontes'/v}')}}" for k, v in FONTS.items())
    font, layout = cfg["font"], cfg["layout"]
    linhas = [("TERCEIRÃO", 0, 0)] if layout == "junto" else [("TER", -.18, 0), ("CEI", .02, 1), ("RÃO", .2, 2)]
    tx = "".join(f'<text data-l="{i}" x="0" y="0" text-anchor="middle">{t}</text>' for i, (t, dx, row) in enumerate(linhas))
    hatch = (f'<pattern id="h" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate({cfg.get("ang",38)})">'
             f'<rect width="16" height="16" fill="{LIL}"/><path d="M0 4 H16 M0 12 H16" stroke="{LUZ}" stroke-width="2.2" opacity=".55"/><path d="M0 8 H16" stroke="{ROX}" stroke-width="1.4" opacity=".35"/></pattern>')
    defs = hatch + "".join(rough(i, s=sc) for i, sc in [(1, 5), (2, 7), (3, 4), (4, 9)]) + \
        f'<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="38"/></filter>' + \
        '<filter id="spray"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="1" seed="5" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 -3 1.9" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>'
    els = (f'<g id="crown" class="el">{CROWN}</g><g id="cap" class="el">{CAP}</g>'
           + "".join(f'<g class="sp el" data-i="{i}">{SPARK}</g>' for i in range(6))
           + '<path id="swoosh" class="el2" d="M0 22 Q180 -6 470 4 L150 34 Q330 30 560 24" fill="none" style="stroke-width:9px"/>'
           + ('<text id="ano" text-anchor="middle">202<tspan style="font-size:128%">7</tspan></text>' if cfg["font"] == "masa" else '<text id="ano" text-anchor="middle">2027</text>'))
    body = f'''<svg id=s xmlns="http://www.w3.org/2000/svg"><defs>{defs}</defs><g id=all>
<g id=glow filter="url(#glow)" opacity=".28"><g class=tw fill="{LIL}">{tx}</g></g>
<g id=shadow fill="{ESC}" stroke="{ESC}" stroke-width="{cfg.get("bloco",34)}" stroke-linejoin="round" filter="url(#r4)"><g class=tw>{tx}</g></g>
<g id=line0 fill="none" stroke="{ROX}" stroke-width="5" filter="url(#r2)"><g class=tw style="stroke-width:{cfg.get("bloco",34)+6}px">{tx}</g></g>
<g id=fill fill="url(#h)" filter="url(#r3)"><g class=tw>{tx}</g></g>
<g id=spray fill="{LUZ}" opacity=".18" filter="url(#spray)"><g class=tw>{tx}</g></g>
<g id=dash fill="none" stroke="{ROX}" stroke-width="2.6" stroke-dasharray="9 7" opacity=".8" filter="url(#r1)"><g class=tw style="transform:translate(-4px,-4px)">{tx}</g></g>
<g id=out1 fill="none" stroke="{LUZ}" stroke-width="4.5" filter="url(#r2)"><g class=tw>{tx}</g></g>
<g id=out2 fill="none" stroke="{LUZ}" stroke-width="2.2" opacity=".8" filter="url(#r4)"><g class=tw style="transform:translate(3px,2px)">{tx}</g></g>
<g id=elsglow filter="url(#glow)" opacity=".25" stroke="{LIL}" stroke-width="10" fill="none"></g>
<g id=els stroke="{LUZ}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" fill="none" filter="url(#r2)">{els}</g>
<g id=els2 stroke="{LIL}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="none" opacity=".85" filter="url(#r4)"></g>
</g></svg>'''
    js = "const CFG=" + json.dumps(cfg) + ";const LIN=" + json.dumps(linhas) + r""";
document.fonts.ready.then(()=>setTimeout(()=>{
 const tw=[...document.querySelectorAll('.tw')];const px=CFG.px;
 tw.forEach(g=>{g.style.fontFamily=CFG.font;g.style.fontSize=px+'px';});
 // posiciona linhas (sílabas em escada, encostadas)
 tw.forEach(g=>{[...g.querySelectorAll('text')].forEach(t=>{const i=+t.dataset.l;const L=LIN[i];t.setAttribute('x',L[1]*px*2.2);t.setAttribute('y',L[2]*px*CFG.lh);});});
 const bb=document.querySelector('#fill .tw').getBBox();
 const W=bb.width,H=bb.height,x0=bb.x,y0=bb.y;
 const put=(id,x,y,s,r)=>{const e=document.getElementById(id);e.setAttribute('transform',`translate(${x},${y}) rotate(${r}) scale(${s})`);};
 const c=CFG.el; // posições relativas ao bloco de texto
 put('crown',x0+W*c.crown[0],y0+H*c.crown[1],px/100*c.crown[2],c.crown[3]);
 put('cap',x0+W*c.cap[0],y0+H*c.cap[1],px/100*c.cap[2],c.cap[3]);
 put('swoosh',x0+W*c.sw[0],y0+H*c.sw[1],W/560*c.sw[2],c.sw[3]);
 const ano=document.getElementById('ano');ano.style.fontFamily=CFG.font;ano.style.fontSize=(px*c.ano[2])+'px';ano.setAttribute('transform',`translate(${x0+W*c.ano[0]},${y0+H*c.ano[1]}) rotate(${c.ano[3]})`);
 ano.setAttribute('fill','url(#h)');ano.setAttribute('stroke','"""+LUZ+r"""');ano.setAttribute('stroke-width','3');
 document.querySelectorAll('.sp').forEach((e,i)=>{const p=c.sp[i];if(!p){e.remove();return;}e.setAttribute('transform',`translate(${x0+W*p[0]},${y0+H*p[1]}) scale(${px/170*p[2]})`);});
 // segunda passada dos elementos (traço duplo de mão) + brilho
 const els=document.getElementById('els');document.getElementById('els2').innerHTML=els.innerHTML.replace(/id="[^"]*"/g,'');
 document.getElementById('els2').setAttribute('transform','translate(3,3)');
 document.getElementById('elsglow').innerHTML=els.innerHTML.replace(/id="[^"]*"/g,'');
 const s=document.getElementById('s');const a=document.getElementById('all').getBBox();const m=90;
 s.setAttribute('viewBox',`${a.x-m} ${a.y-m} ${a.width+2*m} ${a.height+2*m}`);
},250));"""
    bg = "radial-gradient(ellipse 62% 48% at 50% 46%,#2A1838 0%,#0A0A0C 74%)" if fundo else "transparent"
    return (f"<!doctype html><html><head><meta charset=utf-8><style>{ff}body{{margin:0;width:1500px;height:1800px;background:{bg}}}"
            f"#s{{position:absolute;left:90px;top:160px;width:1320px;height:1480px;overflow:visible}}#ano{{font-weight:400}}</style></head><body>{body}<script>{js}</script></body></html>")
EJ = dict(crown=(.05, -.50, 1.1, -14), cap=(.84, -.52, 1.2, 14), sw=(.06, 1.04, .92, -2), ano=(.78, 1.62, .62, -5),
          sp=[(-.06, .20, 1), (1.03, .20, .8), (.45, -.32, .7), (1.02, 1.05, .9), (.00, 1.45, .7), None])
ES = dict(crown=(.06, -.17, .95, -14), cap=(.62, -.13, .82, 14), sw=(.04, 1.0, .98, -4), ano=(.78, 1.12, .55, -6),
          sp=[(-.08, .42, 1), (1.04, .22, .8), (.92, -.06, .6), (1.04, .66, .8), (-.05, .82, .7), None])
V = []
for f in ("masa", "fortune"):
    V.append(dict(font=f, layout="junto", px=240, lh=0, el=EJ))
    V.append(dict(font=f, layout="silabas", px=300, lh=.92, el=ES))
if __name__ == "__main__":
    so = sys.argv[1:]
    lista = [(f"T{i+1:02d}", page(c)) for i, c in enumerate(V) if not so or f"T{i+1:02d}" in so]
    render(lista, OUT)
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28); n = len(V); cols = 2
    cv = Image.new("RGB", (cols * 500, ((n + cols - 1) // cols) * 600), (10, 10, 12))
    for j in range(n):
        p = OUT / f"T{j+1:02d}.png"
        if p.exists():
            im = Image.open(p).convert("RGB").resize((500, 600)); ImageDraw.Draw(im).text((10, 8), f"T{j+1:02d} {V[j]['font']} {V[j]['layout']}", font=ft, fill="#FFD84D"); cv.paste(im, ((j % cols) * 500, (j // cols) * 600))
    cv.save(OUT / "folha.jpg", quality=90)
