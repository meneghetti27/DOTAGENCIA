"""Opção 3 v4 — composição da ref (Workation) com vetor de linha no meio: capelo de formando + diploma enrolado com fita,
estrelinhas. 1 cor. 3 fontes de título. -> opcao3/v4/"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
A = Path(__file__).parent.resolve(); OUT = A / "opcao3/v4"; OUT.mkdir(parents=True, exist_ok=True)
def capelo(c, bg):
    return f'''<svg viewBox="0 0 600 330" width="560" style="display:block;margin:-10px auto 0" fill="{bg}" stroke="{c}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
 <!-- diploma enrolado atrás, na diagonal -->
 <g transform="rotate(-14 300 250)">
  <rect x="80" y="225" width="440" height="52" rx="26"/>
  <ellipse cx="520" cy="251" rx="14" ry="26"/><ellipse cx="520" cy="251" rx="5" ry="11"/>
  <path d="M110 232 v38 M140 230 v42" fill="none"/>
  <path d="M285 225 v52 M315 225 v52" fill="none"/>
  <path d="M300 277 l-38 50 l20 -4 l6 18 l12 -64 l12 64 l6 -18 l20 4 z"/>
 </g>
 <!-- base do capelo -->
 <path d="M190 150 v62 q110 48 220 0 v-62"/>
 <path d="M190 192 q110 46 220 0" fill="none"/>
 <!-- tábua -->
 <path d="M300 40 L540 118 L300 196 L60 118 Z"/>
 <path d="M300 54 L512 118" fill="none" stroke-width="3"/>
 <!-- botão + borla -->
 <ellipse cx="300" cy="118" rx="14" ry="7"/>
 <path d="M300 118 Q420 140 448 178 L448 232" fill="none"/>
 <path d="M436 232 h24 l8 46 h-40 z"/>
 <path d="M436 248 v28 M448 248 v30 M460 248 v28" fill="none" stroke-width="3"/>
 <!-- estrelinhas -->
 <path d="M70 40 l6 16 16 6 -16 6 -6 16 -6 -16 -16 -6 16 -6z M560 30 l5 12 12 5 -12 5 -5 12 -5 -12 -12 -5 12 -5z M545 210 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4z"/>
</svg>'''
def html(f, cor, bg="#0A0A0C"):
    ff = f"@font-face{{font-family:S;src:url('file://{A}/fontes/script/{f}.woff2')}}@font-face{{font-family:K;src:url('file://{A}/fontes/inter-700.woff2')}}"
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{ff}
body{{margin:0;width:1500px;height:1800px;background:{bg};color:{cor}}}
#b{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);text-align:center;width:1000px}}
.t{{font-family:S;font-size:250px;line-height:.85;transform:rotate(-6deg)}}
.s{{font-family:S;font-size:96px;line-height:1;margin-top:6px}} .s b{{font-weight:400;font-size:150px;position:relative;top:22px;margin:0 6px}}
.k{{font-family:K;font-size:26px;letter-spacing:.14em;transform:scaleX(.82);margin-top:18px}}
.a{{font-family:S;font-size:84px;line-height:1;margin-top:8px}}
.p{{font-family:K;font-size:24px;letter-spacing:.2em;transform:scaleX(.82);margin-top:10px}}
</style></head><body><div id=b>
<div class=t>Terceirão</div><div class=s>Turma <b>&amp;</b> 2027</div>
{capelo(cor, bg if bg != "transparent" else "#0A0A0C")}
<div class=k>COLÉGIO MÃE DE DEUS · PORTO ALEGRE · RS</div>
<div class=a>Os Formandos</div><div class=p>3º ANO · ENSINO MÉDIO · EST. 2027</div>
</div></body></html>'''
def png(n, h, t=False):
    p = OUT / "_t.html"; p.write_text(h)
    subprocess.run(["node", str(A.parent / "tools/html-to-png-exato.js"), str(p), str(OUT / f"{n}.png"), "1500", "1800", "1", "t" if t else ""], check=True); p.unlink()
V = [("norican", "#E4CFF7"), ("norican", "#996BB3"), ("lobster-two", "#E4CFF7"), ("damion", "#E4CFF7")]
for i, (f, c) in enumerate(V, 1): png(f"I{i:02d}", html(f, c))
ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28); cv = Image.new("RGB", (2400, 1000), "#0A0A0C")
for i in range(4):
    im = Image.open(OUT / f"I{i+1:02d}.png").convert("RGB").crop((200, 300, 1300, 1500)).resize((600, 655))
    ImageDraw.Draw(im).text((10, 6), f"I{i+1:02d}", font=ft, fill="#FFD84D"); cv.paste(im, (i * 600, 170))
cv.save(OUT / "I.jpg", quality=90)
