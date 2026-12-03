"""Opção 3 — 30 opções com a letra 04 (Norican): costas (ref Workation) + escudo redondo da frente, variando
vetor do meio, inclinação/arco do título, ordem das linhas, cor e detalhes do escudo. -> opcao3/v6/J01..J30 + folhas"""
import itertools, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from opcao3_capelo import capelo
A = Path(__file__).parent.resolve(); OUT = A / "opcao3/v6"; OUT.mkdir(parents=True, exist_ok=True)
FF = (f"@font-face{{font-family:S;src:url('file://{A}/fontes/script/norican.woff2')}}"
      f"@font-face{{font-family:O;src:url('file://{A}/fontes/script/oswald.woff2')}}")
def cap_small(c, bg, x, y, s):
    return (f'<g fill="{bg}" stroke="{c}" stroke-width="{5/s:.1f}" stroke-linejoin="round" stroke-linecap="round" transform="translate({x} {y}) scale({s})">'
            '<path d="M-48 -4 v26 q48 20 96 0 v-26"/><path d="M0 -50 L95 -18 L0 14 L-95 -18 Z"/><path d="M0 -18 Q50 -10 62 8 V36" fill="none"/><path d="M56 36 h12 l4 20 h-20 z"/></g>')
def louro(c, lado):  # ramo de louro em linha
    sx = -1 if lado == "e" else 1
    folhas = "".join(f'<ellipse cx="{sx*(150+8*i)}" cy="{-90+30*i}" rx="22" ry="9" transform="rotate({sx*(60-12*i)} {sx*(150+8*i)} {-90+30*i})"/>' for i in range(7))
    return f'<g fill="none" stroke="{c}" stroke-width="4"><path d="M{sx*140} -110 Q{sx*190} 0 {sx*120} 110" />{folhas}</g>'
def meio(tipo, c, bg):
    if tipo == "capelo": return capelo(c, bg)
    if tipo == "capelo-louro":
        return (f'<svg viewBox="-260 -150 520 300" width="520" style="display:block;margin:0 auto">{louro(c,"e")}{louro(c,"d")}'
                f'{cap_small(c, bg, 0, -10, 1.2)}<text y="105" text-anchor="middle" font-family="O" font-weight="600" font-size="40" letter-spacing="10" fill="{c}">2027</text></svg>')
    if tipo == "27":
        return (f'<svg viewBox="-260 -150 520 300" width="520" style="display:block;margin:0 auto">{louro(c,"e")}{louro(c,"d")}'
                f'<text y="70" text-anchor="middle" font-family="S" font-size="220" fill="{c}">27</text>{cap_small(c, bg, 20, -95, .8)}</svg>')
    return ""
def escudo(c, bg, var, size):
    est = var % 3; topo = ["COLÉGIO MÃE DE DEUS", "TERCEIRÃO · 2027", "COLÉGIO MÃE DE DEUS"][est]
    base = ["PORTO ALEGRE · RS", "COLÉGIO MÃE DE DEUS", "TURMA DE 2027"][est]
    centro = ["Terceirão", "Formandos", "Terceirão"][est]
    extra = ""
    return f'''<svg viewBox="0 0 600 600" width="{size}" height="{size}" style="display:block">
<defs><path id="top{var}" d="M82 300 A218 218 0 0 1 518 300"/><path id="bot{var}" d="M50 300 A250 250 0 0 0 550 300"/></defs>
<g fill="none" stroke="{c}"><circle cx="300" cy="300" r="290" stroke-width="10"/><circle cx="300" cy="300" r="268" stroke-width="4"/>
<circle cx="300" cy="300" r="192" stroke-width="4"/>{'<circle cx="300" cy="300" r="183" stroke-width="2"/>' if var%4<2 else ''}</g>
<g transform="translate(300 300) scale(.62)">{extra}</g>
<g fill="{c}" font-family="O" font-size="44" letter-spacing="6" font-weight="600">
<text text-anchor="middle"><textPath href="#top{var}" startOffset="50%">{topo}</textPath></text>
<text text-anchor="middle"><textPath href="#bot{var}" startOffset="50%">{base}</textPath></text>
<path d="M60 269 l9 22 22 9 -22 9 -9 22 -9 -22 -22 -9 22 -9z"/><path d="M540 269 l9 22 22 9 -22 9 -9 22 -9 -22 -22 -9 22 -9z"/>
<text x="300" y="335" text-anchor="middle" font-family="S" font-size="{100 if centro=='Terceirão' else 88}" font-weight="400" letter-spacing="0" transform="rotate(-8 300 320)">{centro}</text>
<text x="300" y="392" text-anchor="middle" font-size="30" letter-spacing="8">{"TURMA 2027" if est!=2 else "EST. 2027"}</text></g>
{cap_small(c, bg, 300, 195, .85)}</svg>'''
def costas(v, c, bg="#0A0A0C"):
    rot = [-7, -4, -10][v["rot"]]; arco = False
    tit = (f'<svg viewBox="0 0 1200 380" width="1150" style="display:block;margin:0 auto -40px"><path id="arc" d="M60 340 Q600 40 1140 340" fill="none"/>'
           f'<text font-family="S" font-size="270" fill="{c}" text-anchor="middle"><textPath href="#arc" startOffset="50%">Terceirão</textPath></text></svg>') if arco else f'<div class=t style="transform:rotate({rot}deg)">Terceirão</div>'
    sub = ['<div class=r><span>Turma</span><b>&amp;</b><span>2027</span></div>', '<div class=r style="font-size:104px"><span>Formandos</span><b>&amp;</b><span>2027</span></div>',
           '<div class=r><span>Turma</span><span style="font-family:O;font-weight:600;font-size:96px;letter-spacing:.06em;margin-left:22px">2027</span></div>'][v["sub"]]
    baixo = [('COLÉGIO MÃE DE DEUS · PORTO ALEGRE · RS', 'Os Formandos', '3º ANO · ENSINO MÉDIO · EST. 2027'),
             ('3º ANO · ENSINO MÉDIO', 'Mãe de Deus', 'PORTO ALEGRE · RS · EST. 2027'),
             ('COLÉGIO MÃE DE DEUS · ENSINO MÉDIO', 'Turma de 2027', 'PORTO ALEGRE · RIO GRANDE DO SUL')][v["bx"]]
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{FF}
body{{margin:0;width:1500px;height:1800px;background:{bg};color:{c}}}
#b{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:1150px;text-align:center}}
.t{{font-family:S;font-size:300px;line-height:.8;white-space:nowrap}}
.r{{display:flex;justify-content:center;align-items:baseline;gap:20px;margin-top:4px;padding-left:120px;font-family:S;font-size:120px}}
.r b{{font-weight:400;font-size:170px;position:relative;top:16px}}
.k{{font-family:O;font-weight:600;font-size:34px;letter-spacing:.14em;margin-top:10px}}
.a{{font-family:S;font-size:100px;line-height:1;margin-top:4px}} .p{{font-family:O;font-weight:600;font-size:30px;letter-spacing:.22em;margin-top:6px}}
</style></head><body><div id=b>{tit}{sub}{meio(v["meio"], c, bg)}
<div class=k>{baixo[0]}</div><div class=a>{baixo[1]}</div><div class=p>{baixo[2]}</div></div></body></html>'''
def frente(var, c, bg="#0A0A0C"):
    return f"<!doctype html><html><head><meta charset=utf-8><style>{FF}body{{margin:0;width:1500px;height:1800px;background:{bg}}}#b{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)}}</style></head><body><div id=b>{escudo(c, bg, var, 1100)}</div></body></html>"
def png(n, h):
    p = OUT / f"_{n}.html"; p.write_text(h)
    subprocess.run(["node", str(A.parent / "tools/html-to-png-exato.js"), str(p), str(OUT / f"{n}.png"), "1500", "1800"], check=True); p.unlink()
CORES = ["#E4CFF7", "#996BB3", "#FFFFFF"]
MEIOS = ["capelo", "capelo-louro", "27"]
V = []
for k in range(30):
    V.append(dict(meio=MEIOS[k % 3], rot=(k // 3) % 3, sub=(k // 9) % 3 if k < 27 else k % 3, bx=(k + k // 3) % 3, cor=CORES[(k // 10) % 3], esc=k % 6))
if __name__ == "__main__":
    for i, v in enumerate(V, 1):
        png(f"J{i:02d}-costas", costas(v, v["cor"])); png(f"J{i:02d}-frente", frente(v["esc"], v["cor"]))
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
    for s in range(0, 30, 10):
        cv = Image.new("RGB", (2500, 1500), "#0A0A0C")
        for j in range(10):
            n = f"J{s+j+1:02d}"; x, y = (j % 5) * 500, (j // 5) * 750
            a = Image.open(OUT / f"{n}-costas.png").convert("RGB").crop((100, 250, 1400, 1550)).resize((500, 500))
            b = Image.open(OUT / f"{n}-frente.png").convert("RGB").crop((150, 300, 1350, 1500)).resize((220, 220))
            ImageDraw.Draw(a).text((8, 6), n, font=ft, fill="#FFD84D"); cv.paste(a, (x, y)); cv.paste(b, (x + 140, y + 510))
        cv.save(OUT / f"J{s//10+1}.jpg", quality=90)
