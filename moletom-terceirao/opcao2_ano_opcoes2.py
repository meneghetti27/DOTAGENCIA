"""2ª rodada de jeitos de colocar o ano no logo 20 (dono: 1ª rodada 'horrível'). -> opcao2/logo/ano-opcoes-2/"""
import opcao2_letra as ol, opcao2_logo as lg
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
A = Path(__file__).parent.resolve(); OUT = A / "opcao2/logo/ano-opcoes-2"; OUT.mkdir(parents=True, exist_ok=True); ol.OUT = OUT
V = lg.V[19]; fill, dk = V[0], V[1]
L3 = ('<div class=l style="font-size:400px">TER</div><div class=l style="font-size:400px">CEI</div>'
      '<div class=l style="font-size:400px;position:relative;left:.06em">RÃO</div>')
N = '20<span style="display:inline-block;transform:scale(1.15);transform-origin:50% 90%">2</span><span style="display:inline-block;transform:scale(1.3);transform-origin:50% 90%">7</span>'
def caixa(fundo="", frente=""):
    return f'<div style="position:relative;display:grid;justify-items:center">{fundo}<div style="position:relative;z-index:2;display:grid;justify-items:center">{L3}</div>{frente}</div>'
AB = "position:absolute;white-space:nowrap;"
OP = [
 ("2027 como 4ª linha, mesma largura", L3 + f'<div class=l style="font-size:400px">{N}</div>'),
 ("2027 gigante vazado atrás", caixa(fundo=f'<div style="{AB}left:50%;top:50%;transform:translate(-50%,-50%) rotate(-8deg);font-family:G;font-size:620px;color:transparent;-webkit-text-stroke:10px {dk};opacity:.9;z-index:0">{N}</div>')),
 ("Assinatura em spray por cima", caixa(frente=f'<div style="{AB}right:-6%;bottom:-6%;z-index:5;transform:rotate(-10deg);font-family:SP;font-size:260px;color:#fff;-webkit-text-stroke:8px {dk};paint-order:stroke fill;filter:drop-shadow(10px 12px 0 {dk})">2027</div>')),
 ("'27 adesivo no canto", caixa(frente=f'<div class=m3 style="{AB}right:-14%;bottom:-8%;z-index:5;transform:rotate(-12deg);font-size:330px">’27</div>')),
 ("27 gigante sólido atrás", caixa(fundo=f'<div style="{AB}left:50%;top:48%;transform:translate(-50%,-50%);font-family:G;font-size:1100px;color:{dk};opacity:.55;z-index:0">27</div>')),
 ("20 em cima / 27 embaixo (diagonal)", caixa(frente=f'<div class=m3 style="{AB}left:-12%;top:-10%;z-index:5;transform:rotate(-10deg);font-size:230px">20</div><div class=m3 style="{AB}right:-12%;bottom:-10%;z-index:5;transform:rotate(-10deg);font-size:230px">27</div>')),
 ("Marcador por cima, inclinado", caixa(frente=f'<div style="{AB}left:50%;bottom:-11%;z-index:5;transform:translateX(-40%) rotate(-6deg);font-family:PM;font-size:230px;color:{fill};-webkit-text-stroke:10px {dk};paint-order:stroke fill;filter:drop-shadow(8px 10px 0 {dk})">2027</div>')),
 ("20|27 grande na lateral", f'<div style="display:flex;align-items:center;gap:60px"><div style="display:grid;justify-items:center">{L3}</div><div style="display:grid;line-height:.85"><div class=m3 style="font-size:330px">20</div><div class=m3 style="font-size:330px">27</div></div></div>'),
]
if __name__ == "__main__":
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22); pngs = []
    sh = ",".join(f"{i}px {i*1.2:.1f}px 0 {dk}" for i in range(1, 40))
    ff = "".join(f"@font-face{{{{font-family:{k};src:url('file://{A/'fontes'/v}')}}}}" for k, v in [("SP", "sedgwick-ave-display.ttf"), ("PM", "permanent-marker.ttf")])
    extra = ff + lg.css(V) + f" .m3{{{{font-family:G;position:relative;line-height:.9;color:{fill};-webkit-text-stroke:12px {dk};paint-order:stroke fill;text-shadow:{sh}}}}}"
    ol.oc.BASE = lg.base.replace("</style>", extra + "</style>")
    for i, (t, body) in enumerate(OP, 1):
        ol.oc.palavra = lambda w, a, b=body: f'<div style="display:grid;justify-items:center">{b}</div>'
        ol.um(lg.F, f"{i:02d}", True); pngs.append((t, OUT / f"{i:02d}.png"))
    c = Image.new("RGB", (4 * 450, 2 * 590), "#0A0A0C")
    for k, (t, p) in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((450, 540)); ImageDraw.Draw(im).text((10, 6), f"{k+1:02d}", font=ft, fill="#FFD84D")
        c.paste(im, ((k % 4) * 450, (k // 4) * 590)); ImageDraw.Draw(c).text(((k % 4) * 450 + 10, (k // 4) * 590 + 552), t, font=ft, fill="#BBB")
    c.save(OUT / "todas.jpg", quality=88)
