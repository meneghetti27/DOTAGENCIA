"""Opção 2: composição igual às referências (camiseta/moletom off-white roxo + DNY), em roxo chapado no moletom preto.
Peças: peito (TER/CEI/RÃO + 2027 + brilho), costas A (palavra grande + planeta com anel atrás + smile derretendo + estrela xadrez
+ brilhos), costas B (globo + TERCEIRÃO 2027 em faixa + xadrez + brilhos), manga (estrelas descendo).
-> opcao2/comp/<fonte>/{peito,costasA,costasB,manga}.png (transparente) + mockup-A.png, mockup-B.png
"""
import subprocess, sys
from pathlib import Path
from PIL import Image
AQUI = Path(__file__).parent
FG = (AQUI / "fontes/groovy").resolve().as_uri(); FO = (AQUI / "fontes").resolve().as_uri()
C = "#996BB3"
FONTES = sys.argv[1:] or ["groovy_orange.otf", "masa_groovy.ttf", "groovy_clouds.otf"]

BASE = """<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:G;src:url('{fg}/{f}')}}
@font-face{{font-family:K;src:url('{fo}/space-grotesk-700.woff2');font-weight:700}}
html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:transparent}}
.l{{font-family:G;line-height:.84;white-space:nowrap;color:{c};text-align:center}}
.l span{{display:inline-block}} .l+.l{{margin-top:-.04em}} .a{{margin-top:-.1em!important}}
.a{{font-family:K;font-weight:700;color:{c};text-align:center;letter-spacing:-.01em}}
svg{{position:absolute;overflow:visible}}
</style></head><body>{corpo}
<script>
document.fonts.ready.then(()=>{{
 document.querySelectorAll('[data-w]').forEach(b=>{{const ls=[...b.querySelectorAll('.l')];const W=+b.dataset.w;
   ls.forEach(l=>{{let fs=300;l.style.fontSize=fs+'px';l.style.fontSize=(fs*W/l.getBoundingClientRect().width)+'px';}});}});
 document.body.dataset.ok=1;}});
</script></body></html>"""

def pula(t, k0=0):
    onda = [(-.05, 1.0, -4), (.04, 1.05, 3), (-.03, .97, -2)]
    return "".join(f'<span style="transform:translateY({onda[(k0+i)%3][0]}em) scale({onda[(k0+i)%3][1]}) rotate({onda[(k0+i)%3][2]}deg)">{c}</span>' for i, c in enumerate(t))

def palavra(w, ano_px, ano="2027"):
    return (f'<div data-w="{w}" style="display:grid;justify-items:center">'
            f'<div class=l>{pula("TER",0)}</div><div class=l>{pula("CEI",1)}</div><div class=l>{pula("RÃO",2)}</div>'
            f'<div class=a style="font-size:{ano_px}px;margin-top:{ano_px*.15:.0f}px">{ano}</div></div>')

def brilho(x, y, s, rot=0):
    return (f'<svg style="left:{x}px;top:{y}px" width="{s}" height="{s}" viewBox="-50 -50 100 100"><path transform="rotate({rot})" fill="{C}" '
            f'd="M0-50C4-12 12-4 50 0C12 4 4 12 0 50C-4 12-12 4-50 0C-12-4-4-12 0-50Z"/></svg>')

def planeta(x, y, r, anel_atras=True):
    # anel em duas metades: a de trás vai antes do texto, a da frente depois (o texto fica "dentro" do anel)
    return (f'<svg style="left:{x-r*1.9}px;top:{y-r*1.1}px" width="{r*3.8}" height="{r*2.2}" viewBox="{-r*1.9} {-r*1.1} {r*3.8} {r*2.2}">'
            f'<g transform="rotate(-18)"><circle r="{r}" fill="none" stroke="{C}" stroke-width="{r*.16}"/>'
            f'<path d="M{-r*.55} {-r*.55} Q0 {-r*.25} {r*.6} {-r*.5}" fill="none" stroke="{C}" stroke-width="{r*.1}" stroke-linecap="round"/>'
            f'<path d="M{-r*.8} {r*.15} Q0 {r*.45} {r*.8} {r*.1}" fill="none" stroke="{C}" stroke-width="{r*.1}" stroke-linecap="round"/>'
            f'<ellipse rx="{r*1.75}" ry="{r*.42}" fill="none" stroke="{C}" stroke-width="{r*.13}"/></g></svg>')

def anel_grande(cx, cy, rx, ry, rot, sw):
    return (f'<svg style="left:{cx-rx-20}px;top:{cy-rx-20}px" width="{2*rx+40}" height="{2*rx+40}" viewBox="{-rx-20} {-rx-20} {2*rx+40} {2*rx+40}">'
            f'<ellipse transform="rotate({rot})" rx="{rx}" ry="{ry}" fill="none" stroke="{C}" stroke-width="{sw}"/></svg>')

def smile(x, y, r):
    gotas = "".join(f'<path d="M{dx} 0 L{dx} {h} A{w} {w} 0 0 0 {dx+2*w} {h} L{dx+2*w} 0Z"/>' for dx, h, w in [(-r*.7, r*1.25, r*.13), (-r*.25, r*1.65, r*.16), (r*.3, r*1.2, r*.12)])
    return (f'<svg style="left:{x-r*1.2}px;top:{y-r*1.2}px" width="{r*2.4}" height="{r*3.2}" viewBox="{-r*1.2} {-r*1.2} {r*2.4} {r*3.2}">'
            f'<g fill="{C}"><circle r="{r}"/>{gotas}</g>'
            f'<g fill="#000" style="mix-blend-mode:destination-out"><ellipse cx="{-r*.35}" cy="{-r*.25}" rx="{r*.11}" ry="{r*.2}"/><ellipse cx="{r*.35}" cy="{-r*.25}" rx="{r*.11}" ry="{r*.2}"/>'
            f'<path d="M{-r*.55} {r*.15} Q0 {r*.75} {r*.55} {r*.15}" fill="none" stroke="#000" stroke-width="{r*.12}" stroke-linecap="round"/></g></svg>')

def estrela_xadrez(x, y, r, rot=12):
    pts = " ".join(f"{(r if i%2==0 else r*.45)*__import__('math').sin(__import__('math').pi*i/5):.1f},{-(r if i%2==0 else r*.45)*__import__('math').cos(__import__('math').pi*i/5):.1f}" for i in range(10))
    q = r / 3.2
    xad = "".join(f'<rect x="{-r+i*q:.1f}" y="{-r+j*q:.1f}" width="{q:.1f}" height="{q:.1f}"/>' for i in range(8) for j in range(8) if (i+j) % 2 == 0)
    return (f'<svg style="left:{x-r}px;top:{y-r}px" width="{2*r}" height="{2*r}" viewBox="{-r} {-r} {2*r} {2*r}"><g transform="rotate({rot})">'
            f'<clipPath id="ce{x}"><polygon points="{pts}"/></clipPath><g clip-path="url(#ce{x})" fill="{C}">{xad}</g>'
            f'<polygon points="{pts}" fill="none" stroke="{C}" stroke-width="{r*.09}" stroke-linejoin="round"/></g></svg>')

def globo(cx, cy, r):
    lat = "".join(f'<ellipse ry="{r*abs(k)/4:.1f}" rx="{r}" />' for k in (1, 2, 3)) + "".join(f'<line x1="{-r}" y1="{r*k/4}" x2="{r}" y2="{r*k/4}"/>' for k in (-3, -2, -1, 1, 2, 3))
    lon = "".join(f'<ellipse rx="{r*k/4:.1f}" ry="{r}"/>' for k in (1, 2, 3))
    return (f'<svg style="left:{cx-r-10}px;top:{cy-r-10}px" width="{2*r+20}" height="{2*r+20}" viewBox="{-r-10} {-r-10} {2*r+20} {2*r+20}">'
            f'<g fill="none" stroke="{C}" stroke-width="{r*.022}"><circle r="{r}" stroke-width="{r*.04}"/><line x1="{-r}" y1="0" x2="{r}" y2="0"/><line x1="0" y1="{-r}" x2="0" y2="{r}"/>{lon}'
            f'{"".join(f"<line x1=\'{-((r*r-(r*k/4)**2)**.5):.1f}\' y1=\'{r*k/4}\' x2=\'{((r*r-(r*k/4)**2)**.5):.1f}\' y2=\'{r*k/4}\'/>" for k in (-3,-2,-1,1,2,3))}</g></svg>')

def xadrez_faixa(x, y, q, n=7, linhas=2, rot=-8):
    sq = "".join(f'<rect x="{i*q}" y="{j*q+(i*q*.12)}" width="{q}" height="{q}"/>' for i in range(n) for j in range(linhas) if (i+j) % 2 == 0)
    return f'<svg style="left:{x}px;top:{y}px" width="{n*q+20}" height="{(linhas+1.5)*q}" viewBox="0 0 {n*q+20} {(linhas+1.5)*q}"><g fill="{C}" transform="rotate({rot} 0 0)">{sq}</g></svg>'

def render(f, nome, w, h, corpo, pasta):
    p = pasta / f"_{nome}.html"
    p.write_text(BASE.format(fg=FG, fo=FO, f=f, w=w, h=h, c=C, corpo=corpo))
    subprocess.run(["node", str(AQUI.parent / "tools/html-to-png-exato.js"), str(p), str(pasta / f"{nome}.png"), str(w), str(h), "1", "t"], check=True)
    p.unlink()

def pecas(f):
    pasta = AQUI / "opcao2/comp" / f.split(".")[0]; pasta.mkdir(parents=True, exist_ok=True)
    W, H = 1600, 1950
    # costas A: anel grande atrás + palavra + planeta, smile, estrela xadrez, brilhos
    costasA = (anel_grande(780, 1010, 690, 150, -16, 26)
               + f'<div style="position:absolute;left:150px;top:190px;width:1100px">{palavra(980, 230)}</div>'
               + planeta(260, 250, 95) + smile(1320, 820, 135) + estrela_xadrez(1290, 330, 120)
               + brilho(110, 560, 110) + brilho(1430, 1420, 120) + brilho(230, 1380, 70) + brilho(1180, 160, 60) + brilho(420, 120, 40))
    render(f, "costasA", W, H, costasA, pasta)
    # costas B: globo com faixa e texto
    costasB = (globo(800, 820, 560)
               + f'<div style="position:absolute;left:0;right:0;top:640px;display:grid;justify-items:center">'
               + f'<div style="background:#0E0B12;padding:20px 50px;border:14px solid {C};border-radius:120px;transform:rotate(-6deg)">'
               + f'<div class=l style="font-size:170px;line-height:1">{pula("TERCEIRÃO")}</div></div>'
               + f'<div class=a style="font-size:130px;margin-top:-10px;transform:rotate(-6deg) translateX(230px);background:#0E0B12;padding:0 24px">2027</div></div>'
               + xadrez_faixa(260, 1290, 70, 8, 2, -10) + brilho(1250, 180, 150) + brilho(1350, 1150, 90) + brilho(180, 330, 70))
    render(f, "costasB", W, H, costasB, pasta)
    # peito
    peito = f'<div style="position:absolute;left:40px;top:40px;width:520px">{palavra(440, 130)}</div>' + brilho(470, 330, 110) + brilho(40, 60, 50)
    render(f, "peito", 620, 860, peito, pasta)
    # manga: estrelas e pontos descendo
    import random; random.seed(5)
    manga = "".join(brilho(random.randint(20, 220), 40 + i * 70, random.choice([30, 40, 55, 70])) if i % 2 == 0 else
                    f'<i style="position:absolute;left:{random.randint(30,230)}px;top:{40+i*70}px;width:{random.choice([10,14,18])}px;height:{random.choice([10,14,18])}px;border-radius:50%;background:{C}"></i>'
                    for i in range(22))
    render(f, "manga", 300, 1640, manga, pasta)
    return pasta

def mockup(pasta):
    from mockup_foto import estampa
    foto = Image.open(AQUI / "referencias/mockups/moletom-preto-frente-costas.png").convert("RGB")
    K = 4
    for v in ("A", "B"):
        base = foto.resize((foto.width * K, foto.height * K), Image.LANCZOS).convert("RGBA")
        estampa(base, Image.open(pasta / f"costas{v}.png").convert("RGBA"), cx=467 * K, cy=180 * K, larg=150 * K, desloc=.5 * K)
        estampa(base, Image.open(pasta / "peito.png").convert("RGBA"), cx=222 * K, cy=118 * K, larg=40 * K, desloc=2)
        m = Image.open(pasta / "manga.png").convert("RGBA").rotate(8, expand=True)
        estampa(base, m, cx=95 * K, cy=232 * K, larg=26 * K, desloc=2)
        base.convert("RGB").save(pasta / f"mockup-{v}.png")

if __name__ == "__main__":
    for f in FONTES:
        mockup(pecas(f)); print("ok", f)
