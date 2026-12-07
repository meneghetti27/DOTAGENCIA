"""Prancheta de votação: as 3 combinações lado a lado, cada uma com costas e frente. -> final-escolhas/prancheta-votacao.png"""
import subprocess
from pathlib import Path
AQ = Path(__file__).parent.resolve(); T = AQ / "transparentes"; AP = AQ / "aplicacoes"
U = lambda p: "file://" + str(p)
FF = (f"@font-face{{font-family:K;src:url('{U(AQ.parent/'fontes/space-grotesk-700.woff2')}')}}@font-face{{font-family:M;src:url('{U(AQ.parent/'fontes/space-mono-400.woff2')}')}}")
NOMES = [("1", "A", "Groovy desgastado"), ("2", "B", "Bolha retrô"), ("3", "C", "Merch vintage")]
col = "".join(f"""<div class=c><div class=top><span class=n>{n}</span><span class=t>{t}</span></div>
<div class=art><img src='{U(T/(c+"-costas.png"))}'><i>COSTAS</i></div>
<div class=row><div class=art2><img src='{U(T/(c+"-frente.png"))}'><i>FRENTE</i></div><div class=art2 style='padding:0'><img src='{U(AP/(c+"-moletom.png"))}' style='object-fit:contain;background:#fff'></div></div></div>""" for n, c, t in NOMES)
html = f"""<html><head><meta charset=utf-8><style>{FF}body{{margin:0;width:2400px;height:1600px;background:radial-gradient(ellipse 70% 60% at 50% 40%,#22132e,#0A0A0C 75%);color:#E4CFF7;font-family:K}}
h1{{position:absolute;left:80px;top:50px;margin:0;font-size:64px;color:#fff}} h1 em{{font-style:normal;color:#B98FD6}} .sub{{position:absolute;right:80px;top:78px;font-family:M;font-size:22px;letter-spacing:.2em;opacity:.8}}
.g{{position:absolute;left:80px;right:80px;top:170px;bottom:70px;display:grid;grid-template-columns:repeat(3,1fr);gap:40px}}
.c{{background:rgba(255,255,255,.03);border:1px solid rgba(228,207,247,.15);border-radius:28px;padding:28px;display:flex;flex-direction:column;gap:18px}}
.top{{display:flex;align-items:center;gap:20px}} .n{{width:84px;height:84px;border-radius:50%;background:#996BB3;color:#fff;font-size:52px;display:flex;align-items:center;justify-content:center}} .t{{font-size:40px;color:#fff}}
.art{{flex:1;position:relative;background:#0E0B12;border-radius:18px}} .art img,.art2 img{{position:absolute;inset:24px;width:calc(100% - 48px);height:calc(100% - 48px);object-fit:contain}}
.row{{height:300px;display:grid;grid-template-columns:1fr 1fr;gap:18px}} .art2{{position:relative;background:#0E0B12;border-radius:18px;overflow:hidden}} .art2[style] img{{inset:0;width:100%;height:100%}}
i{{position:absolute;left:16px;bottom:12px;font-style:normal;font-family:M;font-size:16px;letter-spacing:.2em;opacity:.7}}</style></head><body>
<h1>Terceirão 2027 · <em>vote na sua combinação</em></h1><div class=sub>COLÉGIO MÃE DE DEUS · MOLETOM PRETO</div><div class=g>{col}</div></body></html>"""
p = AQ / "_v.html"; p.write_text(html)
subprocess.run(["node", str(AQ.parents[1] / "tools/html-to-png-exato.js"), str(p), str(AQ / "prancheta-votacao.png"), "2400", "1600", "1", ""], check=True); p.unlink()
print("ok")
