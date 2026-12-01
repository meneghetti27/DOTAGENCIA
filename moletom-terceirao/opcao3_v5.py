"""Opção 3 v5 — mais fiel à ref Workation + escudo redondo (estilo clube de futebol) para a frente.
Costas: título script enorme inclinado com rabicho, subtítulo deslocado com o escudo pequeno no '&' (como a placa 'AC' da ref),
capelo em linha, linhas condensadas. Frente: escudo redondo com as mesmas escritas. -> opcao3/v5/"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
A = Path(__file__).parent.resolve(); OUT = A / "opcao3/v5"; OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(A)); from opcao3_capelo import capelo
def ff(f): return (f"@font-face{{font-family:S;src:url('file://{A}/fontes/script/{f}.woff2')}}"
                   f"@font-face{{font-family:O;src:url('file://{A}/fontes/script/oswald.woff2')}}@font-face{{font-family:K;src:url('file://{A}/fontes/inter-700.woff2')}}")
def escudo(c, bg, size=560, f="S"):
    return f'''<svg viewBox="0 0 600 600" width="{size}" height="{size}" style="display:block">
<defs><path id="top" d="M82 300 A218 218 0 0 1 518 300"/><path id="bot" d="M50 300 A250 250 0 0 0 550 300"/></defs>
<g fill="none" stroke="{c}"><circle cx="300" cy="300" r="290" stroke-width="10"/><circle cx="300" cy="300" r="268" stroke-width="4"/>
<circle cx="300" cy="300" r="192" stroke-width="4"/><circle cx="300" cy="300" r="183" stroke-width="2"/></g>
<g fill="{c}" font-family="O" font-size="44" letter-spacing="6" font-weight="600">
<text text-anchor="middle"><textPath href="#top" startOffset="50%">COLÉGIO MÃE DE DEUS</textPath></text>
<text text-anchor="middle"><textPath href="#bot" startOffset="50%">PORTO ALEGRE · RS</textPath></text>
<path d="M60 300 l9 22 22 9 -22 9 -9 22 -9 -22 -22 -9 22 -9z" transform="translate(-14 -31)"/><path d="M540 300 l9 22 22 9 -22 9 -9 22 -9 -22 -22 -9 22 -9z" transform="translate(-14 -31)"/>

<text x="300" y="335" text-anchor="middle" font-family="{f}" font-size="100" letter-spacing="0" font-weight="400" transform="rotate(-8 300 320)">Terceirão</text>
<text x="300" y="392" text-anchor="middle" font-size="30" letter-spacing="8">TURMA 2027</text></g>
<g fill="{bg}" stroke="{c}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" transform="translate(300 195) scale(.85)">
<path d="M-48 -4 v26 q48 20 96 0 v-26"/><path d="M0 -50 L95 -18 L0 14 L-95 -18 Z"/><path d="M0 -18 Q50 -10 62 8 V36" fill="none"/><path d="M56 36 h12 l4 20 h-20 z"/></g>
</svg>'''
def costas(f, c, bg="#0A0A0C"):
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{ff(f)}
body{{margin:0;width:1500px;height:1800px;background:{bg};color:{c}}}
#b{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:1150px;text-align:center}}
.t{{font-family:S;font-size:300px;line-height:.8;transform:rotate(-7deg);white-space:nowrap}}
.r{{display:flex;justify-content:center;align-items:center;gap:26px;margin-top:-6px;padding-left:120px;font-family:S;font-size:110px}}
.k{{font-family:O;font-weight:600;font-size:34px;letter-spacing:.14em;margin-top:6px}}
.a{{font-family:S;font-size:96px;line-height:1;margin-top:4px}}
.p{{font-family:O;font-weight:600;font-size:30px;letter-spacing:.22em;margin-top:6px}}
</style></head><body><div id=b>
<div class=t>Terceirão</div>
<div class=r style="font-size:120px"><span>Turma</span><span style="font-size:170px;position:relative;top:16px">&amp;</span><span>2027</span></div>
{capelo(c, bg)}
<div class=k>COLÉGIO MÃE DE DEUS · PORTO ALEGRE · RS</div>
<div class=a>Os Formandos</div><div class=p>3º ANO · ENSINO MÉDIO · EST. 2027</div>
</div></body></html>'''
def frente(f, c, bg="#0A0A0C"):
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{ff(f)}body{{margin:0;width:1500px;height:1800px;background:{bg}}}
#b{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)}}</style></head><body><div id=b>{escudo(c, bg, 1100)}</div></body></html>'''
def png(n, h, t=False):
    p = OUT / "_t.html"; p.write_text(h)
    subprocess.run(["node", str(A.parent / "tools/html-to-png-exato.js"), str(p), str(OUT / f"{n}.png"), "1500", "1800", "1", "t" if t else ""], check=True); p.unlink()
FS = ["yesteryear", "satisfy", "rochester", "norican", "playball", "sail"]
if __name__ == "__main__":
    L = "#E4CFF7"
    for i, f in enumerate(FS, 1): png(f"costas-{i:02d}-{f}", costas(f, L)); png(f"frente-{i:02d}-{f}", frente(f, L))
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28); cv = Image.new("RGB", (3000, 1300), "#0A0A0C")
    for i, f in enumerate(FS):
        a = Image.open(OUT / f"costas-{i+1:02d}-{f}.png").convert("RGB").crop((100, 250, 1400, 1550)).resize((500, 500))
        b = Image.open(OUT / f"frente-{i+1:02d}-{f}.png").convert("RGB").crop((150, 300, 1350, 1500)).resize((300, 300))
        ImageDraw.Draw(a).text((8, 6), f"{i+1:02d} {f}", font=ft, fill="#FFD84D"); cv.paste(a, (i * 500, 60)); cv.paste(b, (i * 500 + 100, 620))
    cv.save(OUT / "v5.jpg", quality=90)
