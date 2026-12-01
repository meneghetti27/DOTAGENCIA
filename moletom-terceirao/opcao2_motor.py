"""Motor de logos da opção 2: letras com curva (arco, sorriso, onda, barriga), camadas (3D, contornos, listras 70s, neon)
e ano junto. Usado por opcao2_groovy40.py."""
import math, subprocess, json
from pathlib import Path
A = Path(__file__).parent.resolve()
FONTES = {"masa": "groovy/masa_groovy.ttf", "shrik": "groovy/g_shrikhand.ttf", "cherry": "groovy/g_cherry-bomb-one.ttf",
          "chubby": "groovy/chubby_and_groovy.ttf", "orange": "groovy/groovy_orange.otf", "retro": "groovy/retro_groovy.ttf",
          "yourg": "groovy/your_groovy_font.ttf", "vibes": "groovy/groovy_vibes.otf", "hippie": "groovy/hippie_vintage.otf",
          "magic": "groovy/magic_retro.ttf", "rvibes": "groovy/retrovibes.ttf", "brudy": "groovy/brudy_retro.otf",
          "chemy": "groovy/chemyretro.otf", "rcool": "groovy/retro_cool.otf", "boldy": "groovy/retro_boldy.otf",
          "bagel": "bagel-fat-one.ttf", "modak": "modak.ttf", "titan": "titan-one.ttf", "chicle": "chicle.ttf",
          "bubbles": "rubik-bubbles.ttf", "londrina": "londrina-solid.ttf", "bungee": "bungee.ttf", "marker": "permanent-marker.ttf",
          "sedg": "sedgwick-ave-display.ttf"}
L, R, U, P, B = "#E4CFF7", "#996BB3", "#3E2353", "#7A4C99", "#FFFFFF"
def ln(txt, px=400, curva=None, amp=0.0, rot=0.0, barriga=0.0, ls=0.0, fonte=None, eq=True, mt=0.0, tf="", fix7=None):
    return dict(txt=txt, px=px, curva=curva, amp=amp, rot=rot, barriga=barriga, ls=ls, fonte=fonte, eq=eq, mt=mt, tf=tf, fix7=fix7)
def _spans(l, fonte):
    t = l["txt"]; n = len(t); out = []
    f7 = l["fix7"] if l["fix7"] is not None else (fonte == "masa")
    for i, c in enumerate(t):
        u = 0 if n == 1 else (i - (n - 1) / 2) / ((n - 1) / 2)
        cv, a = l["curva"], l["amp"]
        y = {"arco": -a * (1 - u * u), "sorriso": a * (1 - u * u) - a, "onda": a * math.sin(math.pi * u), "onda2": a * math.sin(2 * math.pi * u * .75),
             "sobe": -a * u, "pula": a * (1 if i % 2 else -1) * .5, None: 0}[cv]
        r = {"arco": l["rot"] * u, "sorriso": -l["rot"] * u, "onda": l["rot"] * math.cos(math.pi * u), "onda2": l["rot"] * math.cos(2 * math.pi * u * .75), "sobe": -l["rot"], "pula": l["rot"] * (1 if i % 2 else -1), None: l["rot"] * u}[cv]
        s = 1 + l["barriga"] * (1 - u * u)
        if f7 and c in "27": s *= 1.28 if c == "7" else 1.12
        out.append(f'<span class=ch style="transform:translateY({y:.3f}em) rotate({r:.2f}deg) scale({s:.3f});transform-origin:50% 80%">{c}</span>')
    return "".join(out)
def camadas_3d(fill=L, dk=U, n=50, dx=1, dy=1.2, sw=18, fora=None, foraw=14, frente_sw=0, frente_cor=None):
    sh = (n, dx, dy)
    c = []
    if fora: c.append(dict(cor=fora, sw=sw + 2 * foraw, sc=fora, sh=sh, shc=fora))
    c.append(dict(cor=dk, sw=sw, sc=dk, sh=sh, shc=dk))
    c.append(dict(cor=fill, sw=frente_sw, sc=frente_cor or dk))
    return c
def camadas_listras(fill=L, cores=(R, U, L, R, U), passo=26, desloc=(0, 0), sombra=None):
    c = []; k = len(cores)
    for i, col in enumerate(cores):
        j = k - i
        c.append(dict(cor=col, sw=passo * 2 * j, sc=col, off=(desloc[0] * j, desloc[1] * j), sh=sombra if i == 0 else None, shc=col))
    c.append(dict(cor=fill, sw=0, sc=fill))
    return c
def camadas_eco(fill=L, cores=(U, P, R), passo=(14, 16), sw=14, dk=U):
    c = []; k = len(cores)
    for i, col in enumerate(cores):
        j = k - i; c.append(dict(cor=col, sw=sw, sc=dk, off=(passo[0] * j, passo[1] * j)))
    c.append(dict(cor=fill, sw=sw, sc=dk))
    return c
def camadas_neon(cor=L, brilho=R):
    return [dict(cor="transparent", sw=22, sc=brilho, glow=brilho), dict(cor="transparent", sw=8, sc=cor)]
def html(linhas, cams, fonte="masa", skew=0, fundo=True, eqmodo="max"):
    ff = "".join(f"@font-face{{font-family:{k};src:url('file://{A/'fontes'/v}')}}" for k, v in FONTES.items())
    css = ["body{margin:0;width:1500px;height:1800px;overflow:hidden;" + ("background:radial-gradient(ellipse 60% 45% at 50% 45%,#1E1229 0%,#0A0A0C 72%)" if fundo else "background:transparent") + "}",
           "#blk{position:absolute;left:0;top:0;transform-origin:0 0}", ".cp{position:absolute;left:0;top:0;width:100%}",
           ".ln{display:flex;justify-content:center;white-space:nowrap;line-height:.86}", ".ln>div{display:inline-block;transform-origin:50% 50%}",
           ".ch{display:inline-block;padding-top:.12em;margin-top:-.12em}"]
    copias = []
    for k, c in enumerate(cams):
        st = f"color:{c['cor']};-webkit-text-stroke:{c['sw']}px {c['sc']};paint-order:stroke fill;"
        if c.get("sh"):
            n, dx, dy = c["sh"]; st += "text-shadow:" + ",".join(f"{dx*i:.1f}px {dy*i:.1f}px 0 {c['shc']}" for i in range(1, n + 1)) + ";"
        if c.get("glow"): st += f"text-shadow:0 0 18px {c['glow']},0 0 40px {c['glow']},0 0 80px {c['glow']};"
        css.append(f".c{k} .ch{{{st}}}")
        off = c.get("off", (0, 0))
        rows = "".join(f'<div class=ln data-i={i} style="margin-top:{l["mt"]}em;font-family:{l["fonte"] or fonte};font-size:{l["px"]}px;letter-spacing:{l["ls"]}em"><div style="transform:{l["tf"]}">{_spans(l, l["fonte"] or fonte)}</div></div>' for i, l in enumerate(linhas))
        copias.append(f'<div class="c{k} {"cp" if k else ""}" style="{"position:relative;" if not k else ""}transform:translate({off[0]}px,{off[1]}px) skewX({skew}deg)">{rows}</div>')
    eq = json.dumps([l["eq"] for l in linhas])
    js = ("document.fonts.ready.then(()=>setTimeout(()=>{const eq=" + eq + ";const b=document.getElementById('blk');b.style.width='3000px';"
          "const cps=[...document.querySelectorAll('#blk>div')];const inner=i=>cps.map(c=>c.querySelectorAll('.ln')[i].firstElementChild);"
          "const ws=eq.map((e,i)=>inner(i)[0].getBoundingClientRect().width);const W=Math.max(...ws.filter((w,i)=>eq[i]));"
          "eq.forEach((e,i)=>{if(e){const t=inner(i);t.forEach(x=>x.style.transform='scaleX('+(W/ws[i])+') '+x.style.transform)}});"
          "setTimeout(()=>{let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;document.querySelectorAll('.ch').forEach(c=>{const r=c.getBoundingClientRect();x0=Math.min(x0,r.left);y0=Math.min(y0,r.top);x1=Math.max(x1,r.right);y1=Math.max(y1,r.bottom)});"
          f"x1+={max([c['sh'][0]*abs(c['sh'][1]) for c in cams if c.get('sh')]+[0])};y1+={max([c['sh'][0]*abs(c['sh'][2]) for c in cams if c.get('sh')]+[0])};"
          "const k=Math.min(1240/(x1-x0),1360/(y1-y0));b.style.transform='translate('+(750-k*(x0+x1)/2)+'px,'+(900-k*(y0+y1)/2)+'px) scale('+k+')';},80)},200))")
    return f"<!doctype html><html><head><meta charset=utf-8><style>{ff}{''.join(css)}</style></head><body><div id=blk>{''.join(copias)}</div><script>{js}</script></body></html>"
def render(lista, pasta):
    """lista = [(nome, html)] -> PNGs 1500x1800 numa só sessão do navegador"""
    pasta.mkdir(parents=True, exist_ok=True); arqs = []
    for nome, h in lista:
        p = pasta / f"_{nome}.html"; p.write_text(h); arqs.append([str(p), str(pasta / f"{nome}.png")])
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:1800}});"
          "const L=JSON.parse(process.argv[1]);for(const [s,o] of L){await p.goto('file://'+s);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(700);"
          "await p.screenshot({path:o,omitBackground:true});}await b.close();})()")
    subprocess.run(["node", "-e", js, json.dumps(arqs)], check=True)
    for s, _ in arqs: Path(s).unlink()
