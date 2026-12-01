"""Opção 2 refeita comparando com as referências do dono:
- serigrafia CHAPADA de 1 cor (roxo no moletom preto), sem contorno branco, sem sombra 3D, sem degradê;
- TER / CEI / RÃO bem centralizado e apertado, letras "pulando" (onda na linha de base, tamanhos levemente diferentes);
- ano embaixo em letra sem serifa pesada, pequeno; brilhos de 4 pontas na mesma cor em volta.
-> opcao2/flat/<n>-<fonte>.png + todas.jpg"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
AQUI = Path(__file__).parent; OUT = AQUI / "opcao2/flat"; OUT.mkdir(parents=True, exist_ok=True)
FG = (AQUI / "fontes/groovy").resolve().as_uri(); FO = (AQUI / "fontes").resolve().as_uri()
FONTES = ["g_shrikhand.ttf", "g_cherry-bomb-one.ttf", "chubby_and_groovy.ttf", "groovy_clouds.otf", "groovy_orange.otf", "groovy_vibes.otf",
          "hippie_mods.otf", "masa_groovy.ttf", "retro_cool.otf", "retro_groovy.ttf", "retrovibes.ttf", "hippie_vintage.otf"]
ROXO = "#996BB3"
ONDA = [(-14, 1.0, -4), (10, 1.04, 3), (-8, .98, -2)]  # (dy, escala, giro) por letra, repete

def html(f):
    def linha(t, k0):
        return "".join(f'<span style="display:inline-block;transform:translateY({ONDA[(k0+i)%3][0]}px) scale({ONDA[(k0+i)%3][1]}) rotate({ONDA[(k0+i)%3][2]}deg)">{c}</span>' for i, c in enumerate(t))
    br = lambda x, y, s: f'<i style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{ROXO};clip-path:polygon(50% 0,58% 42%,100% 50%,58% 58%,50% 100%,42% 58%,0 50%,42% 42%)"></i>'
    return f"""<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:G;src:url('{FG}/{f}')}}
@font-face{{font-family:K;src:url('{FO}/space-grotesk-700.woff2');font-weight:700}}
html,body{{margin:0;width:1500px;height:1800px;overflow:hidden;background:#141216}}
#b{{position:absolute;left:50%;top:46%;transform:translate(-50%,-50%);text-align:center;color:{ROXO}}}
.l{{font-family:G;line-height:.86;white-space:nowrap;font-size:330px}}
.a{{font-family:K;font-weight:700;font-size:120px;letter-spacing:.02em;margin-top:30px}}
</style></head><body>
{br(230,330,90)}{br(1180,260,60)}{br(1230,1100,110)}{br(260,1250,55)}{br(330,700,40)}{br(1150,640,36)}
<div id=b><div class=l>{linha('TER',0)}</div><div class=l>{linha('CEI',1)}</div><div class=l>{linha('RÃO',2)}</div><div class=a>2027</div></div>
<script>document.fonts.ready.then(()=>{{const ls=[...document.querySelectorAll('.l')];
 const w=Math.max(...ls.map(l=>l.getBoundingClientRect().width));const k=820/w;ls.forEach(l=>l.style.fontSize=(330*k)+'px');}})</script>
</body></html>"""

if __name__ == "__main__":
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    pngs = []
    for i, f in enumerate(FONTES, 1):
        h = OUT / f"_{i}.html"; h.write_text(html(f)); p = OUT / f"{i:02d}-{f.split('.')[0]}.png"
        subprocess.run(["node", str(AQUI.parent / "tools/html-to-png-exato.js"), str(h), str(p), "1500", "1800", "1"], check=True); h.unlink(); pngs.append(p)
    c = Image.new("RGB", (6 * 375, 2 * 450), "#141216")
    for k, p in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((375, 450)); ImageDraw.Draw(im).text((10, 6), f"{k+1:02d}", font=ft, fill="#FFD84D")
        c.paste(im, ((k % 6) * 375, (k // 6) * 450))
    c.save(OUT / "todas.jpg", quality=88)
