"""Opção 2 — SÓ A LETRA (sem planeta/smile/globo/brilhos) e apresentada como a arte da opção 1 (fundo escuro com brilho roxo),
não no moletom. -> opcao2/so-letra/<n>-<fonte>.png (+ -transparente) + todas.jpg"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import opcao2_comp as oc
# mesmo tamanho em todas as linhas (as refs não esticam cada linha pra mesma largura) e sem escala/giro por letra
oc.pula = lambda t, k0=0: t
def palavra(w, ano_px, ano="2027"):
    return (f'<div style="display:grid;justify-items:center">'
            f'<div class=l style="font-size:400px">TER</div><div class=l style="font-size:400px">CEI</div><div class=l style="font-size:400px;margin-top:.14em">RÃO</div>'
            f'<div class=a style="font-size:{ano_px}px;margin-top:20px">{ano}</div></div>')
oc.palavra = palavra
AQUI = Path(__file__).parent; OUT = AQUI / "opcao2/so-letra"; OUT.mkdir(parents=True, exist_ok=True)
FONTES = ["groovy_orange.otf", "masa_groovy.ttf", "retro_groovy.ttf"]  # escolhidas 1, 3 e 8
FUNDO = "<div style='position:absolute;inset:0;background:radial-gradient(ellipse 60% 45% at 50% 45%,#1E1229 0%,#0A0A0C 72%)'></div>"
def um(f, nome, fundo):
    corpo = ((FUNDO if fundo else "") + '<div id=blk style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:1200px">' + oc.palavra(0, 190) + '</div>'
             + "<script>document.fonts.ready.then(()=>setTimeout(()=>{const ls=[...document.querySelectorAll('.l')];const W=Math.max(...ls.map(l=>l.getBoundingClientRect().width));ls.forEach(l=>{l.style.display='inline-block';l.style.transform='scaleX('+(W/l.getBoundingClientRect().width)+')'});const a=document.querySelector('.a');a.style.display='inline-block';a.style.transform='scaleX('+(W/a.getBoundingClientRect().width)+')';const b=document.getElementById('blk');const r=b.getBoundingClientRect();"
             + "const k=Math.min(1,1460/r.height,1180/r.width);b.style.transform='translate(-50%,-50%) scale('+k+')';},150))</script>")
    p = OUT / f"_{nome}.html"; p.write_text(oc.BASE.format(fg=oc.FG, fo=oc.FO, f=f, w=1500, h=1800, c=oc.C, corpo=corpo))
    subprocess.run(["node", str(AQUI.parent / "tools/html-to-png-exato.js"), str(p), str(OUT / f"{nome}.png"), "1500", "1800", "1", "" if fundo else "t"], check=True); p.unlink()
if __name__ == "__main__":
    ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34); pngs = []
    for i, f in enumerate(FONTES, 1):
        n = f"{i:02d}-{f.split('.')[0]}"; um(f, n, True); um(f, n + "-transparente", False); pngs.append(OUT / f"{n}.png")
    c = Image.new("RGB", (3 * 375, 450), "#0A0A0C")
    for k, p in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((375, 450)); ImageDraw.Draw(im).text((10, 6), f"{k+1:02d}", font=ft, fill="#FFD84D")
        c.paste(im, ((k % 6) * 375, (k // 6) * 450))
    c.save(OUT / "todas.jpg", quality=88)
