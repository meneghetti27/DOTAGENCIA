"""8 jeitos diferentes de colocar o ano no logo 20 da opção 2 (dono: '2027 não está combinando').
-> opcao2/logo/ano-opcoes/<nn>.png + todas.jpg"""
import opcao2_letra as ol, opcao2_logo as lg
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
OUT = Path(__file__).parent / "opcao2/logo/ano-opcoes"; OUT.mkdir(parents=True, exist_ok=True); ol.OUT = OUT
V = lg.V[19]; fill, dk = V[0], V[1]
L3 = ('<div class=l style="font-size:400px">TER</div><div class=l style="font-size:400px">CEI</div>'
      '<div class=l style="font-size:400px;position:relative;left:.06em">RÃO</div>')
SETE = '20<span style="display:inline-block;transform:scale(1.18);transform-origin:50% 85%">2</span><span style="display:inline-block;transform:scale(1.3);transform-origin:50% 85%">7</span>'
OP = [
 ("Mesma fonte, 7 corrigido, com 3D", L3 + f'<div class="m3" style="font-size:190px;margin-top:.3em;left:.6em">{SETE}</div>'),
 ("Pequeno, chapado, espaçado", L3 + f'<div class="mf" style="font-size:110px;margin-top:.6em;letter-spacing:.4em;left:.5em">2027</div>'),
 ("Em selo (pílula)", L3 + f'<div style="margin-top:.5em;position:relative;left:.4em;background:{dk};border-radius:999px;padding:14px 56px"><div class="mf" style="font-size:120px;color:{fill};letter-spacing:.12em">2027</div></div>'),
 ("27 grande", L3 + f'<div class="m3" style="font-size:300px;margin-top:.15em;left:.5em">27</div>'),
 ("TURMA 2027 em cima", f'<div class="mf" style="font-size:90px;letter-spacing:.35em;margin-bottom:.4em">TURMA 2027</div>' + L3),
 ("Ano nas laterais", f'<div style="position:relative;display:grid;justify-items:center">{L3}<div class="mf" style="position:absolute;left:-1.2em;top:45%;font-size:90px;transform:translateY(-50%) rotate(-90deg);letter-spacing:.3em">20</div><div class="mf" style="position:absolute;right:-1.6em;top:45%;font-size:90px;transform:translateY(-50%) rotate(90deg);letter-spacing:.3em">27</div></div>'),
 ("Sem ano", L3),
 ("Ano na faixa embaixo", L3 + f'<div style="margin-top:.7em;position:relative;left:.4em;border-top:10px solid {dk};border-bottom:10px solid {dk};padding:10px 40px"><div class="mf" style="font-size:110px;letter-spacing:.5em">2027</div></div>'),
]
if __name__ == "__main__":
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22); pngs = []
    sh = ",".join(f"{i}px {i*1.2:.1f}px 0 {dk}" for i in range(1, 40))
    extra = lg.css(V) + (f" .m3{{{{font-family:G;position:relative;z-index:5;line-height:.9;color:{fill};-webkit-text-stroke:12px {dk};paint-order:stroke fill;text-shadow:{sh}}}}}"
                         f" .mf{{{{font-family:K;font-weight:700;color:{fill};position:relative;line-height:1}}}}")
    ol.oc.BASE = lg.base.replace("</style>", extra + "</style>")
    for i, (t, body) in enumerate(OP, 1):
        ol.oc.palavra = lambda w, a, b=body: f'<div style="display:grid;justify-items:center">{b}</div>'
        ol.um(lg.F, f"{i:02d}", True); pngs.append((t, OUT / f"{i:02d}.png"))
    c = Image.new("RGB", (4 * 450, 2 * 590), "#0A0A0C")
    for k, (t, p) in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((450, 540)); d = ImageDraw.Draw(im); d.text((10, 6), f"{k+1:02d}", font=ft, fill="#FFD84D")
        c.paste(im, ((k % 4) * 450, (k // 4) * 590)); ImageDraw.Draw(c).text(((k % 4) * 450 + 10, (k // 4) * 590 + 548), t, font=ft, fill="#BBB")
    c.save(OUT / "todas.jpg", quality=88)
