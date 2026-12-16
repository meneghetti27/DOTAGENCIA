"""Prancheta de votação: 6 combinações (opções 1–3 em cima, opção 4 embaixo), cada uma com costas, frente e moletom.
-> final-escolhas/prancheta-votacao.png  (dono 16/12: "botar opção 4 na votação")"""
import subprocess
from pathlib import Path
AQ = Path(__file__).parent.resolve(); T = AQ / "transparentes"; AP = AQ / "aplicacoes"
U = lambda p: "file://" + str(p)
FF = (f"@font-face{{font-family:K;src:url('{U(AQ.parent/'fontes/space-grotesk-700.woff2')}')}}@font-face{{font-family:M;src:url('{U(AQ.parent/'fontes/space-mono-400.woff2')}')}}")
O4 = AQ.parent / "opcao4"
# (número, título, costas, frente, moletom, fundo do moletom)
ITENS = [("1", "Groovy desgastado", T/"A-costas.png", T/"A-frente.png", AP/"A-moletom.png", "#fff"),
         ("2", "Bolha retrô", T/"B-costas.png", T/"B-frente.png", AP/"B-moletom.png", "#fff"),
         ("3", "Merch vintage", T/"C-costas.png", T/"C-frente.png", AP/"C-moletom.png", "#fff"),
         ("4", "Bolha rabiscada", O4/"final/TERCEIRAO-empilhada-transparente.png", O4/"final/TERCEIRAO-inteira-transparente.png", O4/"mockups/combo-1.jpg", "#d9d9d9"),
         ("5", "Bolha com frases", O4/"final/TERCEIRAO-empilhada-frases-transparente.png", O4/"final/TERCEIRAO-frases-transparente.png", O4/"mockups/combo-2.jpg", "#d9d9d9"),
         ("6", "Letra de caderno", O4/"final/CADERNO-empilhada-transparente.png", O4/"final/CADERNO-inteira-transparente.png", O4/"mockups/combo-3.jpg", "#d9d9d9")]
col = "".join(f"""<div class=c><div class=top><span class=n>{n}</span><span class=t>{t}</span>{'<span class=tag>Opção 4</span>' if int(n) > 3 else ''}</div>
<div class=body><div class=art><img src='{U(co)}'><i>COSTAS</i></div>
<div class=dir><div class=art><img src='{U(fr)}'><i>FRENTE</i></div><div class=art style='padding:0;background:{bg}'><img src='{U(mo)}' style='inset:0;width:100%;height:100%;object-fit:contain'></div></div></div></div>""" for n, t, co, fr, mo, bg in ITENS)
html = f"""<html><head><meta charset=utf-8><style>{FF}body{{margin:0;width:2400px;height:1600px;background:radial-gradient(ellipse 70% 60% at 50% 40%,#22132e,#0A0A0C 75%);color:#E4CFF7;font-family:K}}
h1{{position:absolute;left:80px;top:50px;margin:0;font-size:64px;color:#fff}} h1 em{{font-style:normal;color:#B98FD6}} .sub{{position:absolute;right:80px;top:78px;font-family:M;font-size:22px;letter-spacing:.2em;opacity:.8}}
.g{{position:absolute;left:80px;right:80px;top:160px;bottom:60px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:34px}}
.c{{background:rgba(255,255,255,.03);border:1px solid rgba(228,207,247,.15);border-radius:28px;padding:24px;display:flex;flex-direction:column;gap:16px;min-height:0}}
.top{{display:flex;align-items:center;gap:18px}} .n{{width:64px;height:64px;border-radius:50%;background:#996BB3;color:#fff;font-size:40px;display:flex;align-items:center;justify-content:center}} .t{{font-size:34px;color:#fff}}
.tag{{margin-left:auto;font-family:M;font-size:16px;letter-spacing:.2em;text-transform:uppercase;border:1px solid rgba(228,207,247,.35);border-radius:999px;padding:6px 14px;opacity:.85}}
.body{{flex:1;display:grid;grid-template-columns:1.05fr 1fr;gap:16px;min-height:0}} .dir{{display:grid;grid-template-rows:1fr 1fr;gap:16px;min-height:0}}
.art{{position:relative;background:#0E0B12;border-radius:16px;overflow:hidden;min-height:0}} .art img{{position:absolute;left:18px;top:14px;width:calc(100% - 36px);height:calc(100% - 50px);object-fit:contain}}
i{{position:absolute;left:14px;bottom:10px;font-style:normal;font-family:M;font-size:14px;letter-spacing:.2em;opacity:.7}}</style></head><body>
<h1>Terceirão 2027 · <em>vote na sua combinação</em></h1><div class=sub>COLÉGIO MÃE DE DEUS · MOLETOM PRETO</div><div class=g>{col}</div></body></html>"""
p = AQ / "_v.html"; p.write_text(html)
subprocess.run(["node", str(AQ.parents[1] / "tools/html-to-png-exato.js"), str(p), str(AQ / "prancheta-votacao.png"), "2400", "1600", "1", ""], check=True); p.unlink()
print("ok")
