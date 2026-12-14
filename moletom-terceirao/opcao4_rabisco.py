"""Opção 4 (última versão, 14/12): ref moletom 'TERCEIRÃO'/'SENIORS' rabiscado. Só inspiração.
Lilás com luz, tudo com traço tremido de mão (feTurbulence+feDisplacementMap), preenchimento em hachura,
coroa e capelo no mesmo traço, 2027 integrado ao risco. Duas montagens: palavra junta e sílabas.
-> opcao4/<nome>.png (fundo) e -transparente.png"""
import sys, json, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
from opcao2_motor import render
A = Path(__file__).parent.resolve(); OUT = A / "opcao4"; OUT.mkdir(exist_ok=True)
FONTS = {"masa": "groovy/masa_groovy.ttf", "street": "dafont/street_shade.ttf", "fortune": "dafont/super_fortune.ttf", "funky": "dafont/funky_star.ttf",
         "bubble": "dafont/bubble_street.ttf", "beat": "dafont/beat_mark.ttf", "gyouth": "dafont/graffiti_youth.otf", "chubby": "groovy/chubby_and_groovy.ttf",
         "cherry": "groovy/g_cherry-bomb-one.ttf", "bagel": "bagel-fat-one.ttf", "sedg": "sedgwick-ave-display.ttf", "marker": "permanent-marker.ttf",
         "heroes": "dafont/urban_heroes.ttf", "hard": "dafont/hard_zone.ttf", "endlove": "dafont/endlove.otf", "modak": "modak.ttf",
         **{k: f"novas/{k}.woff2" for k in ["luckiest-guy", "chewy", "knewave", "gluten", "sniglet", "dynapuff", "kavoon", "chela-one", "lilita-one", "slackey", "freckle-face", "bubblegum-sans", "carter-one", "grandstander", "sour-gummy"]}}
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
    body = f'''<svg id=s xmlns="http://www.w3.org/2000/svg"><defs>{defs}<clipPath id="ct">{tx.replace("<text ", "<text class=ctt ")}</clipPath>
<filter id="soft"><feGaussianBlur stdDeviation="14"/></filter><filter id="sprayedge"><feGaussianBlur stdDeviation="2.2"/></filter></defs><g id=all>
<g id=halo fill="{LIL}" opacity=".22" filter="url(#soft)"><g class=tw>{tx}</g></g>
<g id=base fill="#7E56A3" filter="url(#r3)"><g class=tw>{tx}</g></g>
<g clip-path="url(#ct)"><g id=scrib fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#r1)"></g></g>
<g id=dash fill="none" stroke="#3A2050" stroke-width="2.4" stroke-dasharray="10 8" opacity=".7" filter="url(#r1)"><g class=tw style="transform:translate(-5px,-5px)">{tx}</g></g>
<g id=o1 fill="none" stroke="{LIL}" stroke-width="5" stroke-linejoin="round" filter="url(#r2)"><g class=tw>{tx}</g></g>
<g id=o2 fill="none" stroke="{LUZ}" stroke-width="2.4" opacity=".9" filter="url(#r4)"><g class=tw style="transform:translate(4px,-3px)">{tx}</g></g>
<g id=o3 fill="none" stroke="{LIL}" stroke-width="1.8" opacity=".7" filter="url(#r1)"><g class=tw style="transform:translate(-3px,4px)">{tx}</g></g>
<g id=elsglow></g>
<g id=els stroke="{LIL}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" fill="none" filter="url(#r2)">{els}</g>
<g id=els2 stroke="{LUZ}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none" opacity=".85" filter="url(#r4)"></g>
<g id=els3 stroke="{LIL}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" fill="none" opacity=".6" filter="url(#r1)"></g>
</g></svg>'''
    js = "const CFG=" + json.dumps(cfg) + ";const LIN=" + json.dumps(linhas) + r""";
document.fonts.ready.then(()=>setTimeout(()=>{
 const tw=[...document.querySelectorAll('.tw')];const px=CFG.px;
 tw.forEach(g=>{g.style.fontFamily=CFG.font;g.style.fontSize=px+'px';});document.querySelectorAll('.ctt').forEach(t=>{t.style.fontFamily=CFG.font;t.style.fontSize=px+'px';});
 // posiciona linhas (sílabas em escada, encostadas)
 [...tw.flatMap(g=>[...g.querySelectorAll('text')]),...document.querySelectorAll('.ctt')].forEach(t=>{const i=+t.dataset.l;const L=LIN[i];t.setAttribute('x',L[1]*px*2.2);t.setAttribute('y',L[2]*px*CFG.lh);});
 const bb=document.querySelector('#base .tw').getBBox();
 const W=bb.width,H=bb.height,x0=bb.x,y0=bb.y;
 const put=(id,x,y,s,r)=>{const e=document.getElementById(id);e.setAttribute('transform',`translate(${x},${y}) rotate(${r}) scale(${s})`);};
 const c=CFG.el; // posições relativas ao bloco de texto
 put('crown',x0+W*c.crown[0],y0+H*c.crown[1],px/100*c.crown[2],c.crown[3]);
 put('cap',x0+W*c.cap[0],y0+H*c.cap[1],px/100*c.cap[2],c.cap[3]);
 put('swoosh',x0+W*c.sw[0],y0+H*c.sw[1],W/560*c.sw[2],c.sw[3]);
 const ano=document.getElementById('ano');ano.style.fontFamily=CFG.font;ano.style.fontSize=(px*c.ano[2])+'px';ano.setAttribute('transform',`translate(${x0+W*c.ano[0]},${y0+H*c.ano[1]}) rotate(${c.ano[3]})`);
 
 document.querySelectorAll('.sp').forEach((e,i)=>{const p=c.sp[i];if(!p){e.remove();return;}e.setAttribute('transform',`translate(${x0+W*p[0]},${y0+H*p[1]}) scale(${px/170*p[2]})`);});
 // segunda passada dos elementos (traço duplo de mão) + brilho
 const els=document.getElementById('els');document.getElementById('els2').innerHTML=els.innerHTML.replace(/id="[^"]*"/g,'');
 document.getElementById('els2').setAttribute('transform','translate(3,3)');
 
 document.getElementById('els3').innerHTML=els.innerHTML.replace(/id="[^"]*"/g,'');document.getElementById('els3').setAttribute('transform','translate(-3,2)');
 // rabisco: zigue-zagues de caneta em 2 direções, recortados pelas letras
 let seed=CFG.seed||7;const rnd=()=>{seed=(seed*9301+49297)%233280;return seed/233280;};
 const sc=document.getElementById('scrib');const cores=['#C9A8EC','#E2CDF6','#B28BDB','#EFE3FB'];let d='';
 const zig=(ang,step,amp,cor,w,op)=>{const g=document.createElementNS('http://www.w3.org/2000/svg','g');
   const cx=x0+W/2,cy=y0+H/2;g.setAttribute('transform',`rotate(${ang} ${cx} ${cy})`);const R=Math.hypot(W,H)/2+40;let dd='';
   for(let y=cy-R;y<cy+R;y+=step*(0.7+rnd()*0.6)){let x=cx-R;dd+=`M${x} ${y}`;let up=1;while(x<cx+R){x+=step*(0.8+rnd()*0.9);dd+=` L${x.toFixed(1)} ${(y+up*amp*(0.6+rnd()*0.8)).toFixed(1)}`;up=-up;}}
   const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',dd);p.setAttribute('stroke',cor);p.setAttribute('stroke-width',w);p.setAttribute('opacity',op);g.appendChild(p);sc.appendChild(g);};
 const zig2=(ang,band,step,cor,w,op)=>{const g=document.createElementNS('http://www.w3.org/2000/svg','g');const cx=x0+W/2,cy=y0+H/2;g.setAttribute('transform',`rotate(${ang} ${cx} ${cy})`);const R=Math.hypot(W,H)/2+60;let dd='';for(let y=cy-R;y<cy+R;y+=band*0.72){let x=cx-R;let up=0;dd+=`M${x} ${y}`;while(x<cx+R){x+=step*(0.6+rnd()*0.9);const yy=y+(up?band:0)+(rnd()-.5)*band*0.25;dd+=` L${x.toFixed(1)} ${yy.toFixed(1)}`;up=1-up;}}const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',dd);p.setAttribute('stroke',cor);p.setAttribute('stroke-width',w);p.setAttribute('opacity',op);g.appendChild(p);sc.appendChild(g);};
 if(CFG.estilo!=='spray'&&CFG.estilo!=='limpo'){zig2(-25,px*0.16,px*0.026,'#C9A8EC',px*0.02,1);zig2(-18,px*0.22,px*0.05,'#E2CDF6',px*0.011,.75);zig2(-32,px*0.3,px*0.09,'#F3EAFC',px*0.006,.6);}else{document.getElementById('base').setAttribute('fill','#C9A8EC');document.getElementById('base').setAttribute('filter','url(#r3)');}
 // (zig2 definido acima)
 // ano: mesmo tratamento de traço
 ano.setAttribute('fill','#C9A8EC');ano.setAttribute('stroke','#EFE3FB');ano.setAttribute('stroke-width','3');ano.setAttribute('filter','url(#r2)');
 const s=document.getElementById('s');sc.style.display='none';const a=document.getElementById('all').getBBox();sc.style.display='';const m=90;
 s.setAttribute('viewBox',`${a.x-m} ${a.y-m} ${a.width+2*m} ${a.height+2*m}`);
},250));"""
    bg = "radial-gradient(ellipse 62% 48% at 50% 46%,#2A1838 0%,#0A0A0C 74%)" if fundo else "transparent"
    if cfg.get("estilo") == "limpo":
        body = re.sub(r' filter="url\(#r[0-9]\)"', '', body)
        body = body.replace("<g id=all>", "<style>#o3,#dash,#els3,#halo,#els2,#o2{display:none}</style><g id=all>")
    return (f"<!doctype html><html><head><meta charset=utf-8><style>{ff}body{{margin:0;width:1500px;height:1800px;background:{bg}}}"
            f"#s{{position:absolute;left:90px;top:160px;width:1320px;height:1480px;overflow:visible}}#ano{{font-weight:400}}</style></head><body>{body}<script>{js}</script></body></html>")
EJ = dict(crown=(.05, -.50, 1.1, -14), cap=(.84, -.52, 1.2, 14), sw=(.06, 1.04, .92, -2), ano=(.78, 1.62, .62, -5),
          sp=[(-.06, .20, 1), (1.03, .20, .8), (.45, -.32, .7), (1.02, 1.05, .9), (.00, 1.45, .7), None])
ES = dict(crown=(.06, -.17, .95, -14), cap=(.62, -.13, .82, 14), sw=(.04, .985, .98, -4), ano=(.74, 1.20, .55, -6),
          sp=[(-.08, .42, 1), (1.04, .22, .8), (.92, -.06, .6), (1.04, .66, .8), (-.05, .82, .7), None])
V = []
FS = ["luckiest-guy", "chewy", "knewave", "gluten", "sniglet", "dynapuff", "kavoon", "chela-one", "lilita-one", "slackey", "freckle-face", "masa", "funky", "cherry", "bagel"]
for k, f in enumerate(FS):
    V.append(dict(font=f, layout="junto", px=240, lh=0, el=EJ, estilo="limpo", seed=k + 3))
    V.append(dict(font=f, layout="silabas", px=300, lh=.92, el=ES, estilo="limpo", seed=k + 40))
if __name__ == "__main__":
    so = sys.argv[1:]
    lista = [(f"T{i+1:02d}", page(c)) for i, c in enumerate(V) if not so or f"T{i+1:02d}" in so]
    render(lista, OUT)
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22); n = len(V); cols = 6
    cv = Image.new("RGB", (cols * 400, ((n + cols - 1) // cols) * 480), (10, 10, 12))
    for j in range(n):
        p = OUT / f"T{j+1:02d}.png"
        if p.exists():
            im = Image.open(p).convert("RGB").crop((100, 200, 1400, 1600)).resize((400, 430)); im = im.crop((0, 0, 400, 430)); c2 = Image.new('RGB', (400, 480), (10, 10, 12)); c2.paste(im, (0, 40)); ImageDraw.Draw(c2).text((8, 8), f"{j+1:02d} {V[j]['font']} · {V[j]['layout']}", font=ft, fill="#FFD84D"); cv.paste(c2, ((j % cols) * 400, (j // cols) * 480))
    cv.save(OUT / "folha.jpg", quality=90)
