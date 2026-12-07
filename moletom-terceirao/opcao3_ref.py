"""Opção 3 v3 — copiando a composição da ref Workation: bloco compacto e estreito, título script com subida,
subtítulo script logo abaixo com '&' grande no meio (sobrepondo), linhas pequenas em caixa alta condensada,
assinatura script e linha final. Cor creme-lilás. 8 fontes -> opcao3/v3/H01..H08 + H.jpg"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
A = Path(__file__).parent.resolve(); OUT = A / "opcao3/v3"; OUT.mkdir(parents=True, exist_ok=True)
SC = ["norican", "yellowtail", "damion", "cookie", "grand-hotel", "mr-dafoe", "kaushan-script", "lobster-two"]
def html(f, cor="#E4CFF7"):
    ff = f"@font-face{{font-family:S;src:url('file://{A}/fontes/script/{f}.woff2')}}@font-face{{font-family:K;src:url('file://{A}/fontes/inter-700.woff2')}}"
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{ff}
body{{margin:0;width:1500px;height:1800px;background:#0A0A0C;color:{cor}}}
#b{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);text-align:center;width:1000px}}
.t{{font-family:S;font-size:250px;line-height:.85;transform:rotate(-6deg)}}
.s{{font-family:S;font-size:96px;line-height:1;position:relative;margin-top:6px}}
.s b{{font-weight:400;font-size:150px;position:relative;top:22px;margin:0 6px}}
.k{{font-family:K;font-size:26px;letter-spacing:.14em;transform:scaleX(.82);margin-top:46px}}
.a{{font-family:S;font-size:84px;line-height:1;margin-top:8px}}
.p{{font-family:K;font-size:24px;letter-spacing:.2em;transform:scaleX(.82);margin-top:10px}}
</style></head><body><div id=b>
<div class=t>Terceirão</div>
<div class=s>Turma <b>&amp;</b> 2027</div>
<div class=k>COLÉGIO MÃE DE DEUS · PORTO ALEGRE · RS</div>
<div class=a>Os Formandos</div>
<div class=p>3º ANO · ENSINO MÉDIO · EST. 2027</div>
</div></body></html>'''
for i, f in enumerate(SC, 1):
    p = OUT / "_t.html"; p.write_text(html(f))
    subprocess.run(["node", str(A.parent / "tools/html-to-png-exato.js"), str(p), str(OUT / f"H{i:02d}.png"), "1500", "1800"], check=True)
p.unlink()
ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26); cv = Image.new("RGB", (2400, 1440), "#0A0A0C")
for i, f in enumerate(SC):
    im = Image.open(OUT / f"H{i+1:02d}.png").convert("RGB").crop((150, 450, 1350, 1350)).resize((600, 450))
    ImageDraw.Draw(im).text((10, 6), f"H{i+1:02d} {f}", font=ft, fill="#FFD84D"); cv.paste(im, ((i % 4) * 600, (i // 4) * 480 + 240))
cv.save(OUT / "H.jpg", quality=90)
