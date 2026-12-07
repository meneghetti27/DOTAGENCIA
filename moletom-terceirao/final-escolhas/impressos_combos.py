"""Mais aplicações das combinações A/B/C (impressos e digital): convite, ingresso, posts do feed.
-> final-escolhas/aplicacoes/<c>-convite.png, <c>-ingresso.png, feed-<n>.png"""
import sys, subprocess; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from pathlib import Path
AQ = Path(__file__).parent; T = AQ / "transparentes"; OUT = AQ / "aplicacoes"
U = lambda p: "file://" + str(Path(p).resolve())
FF = (f"@font-face{{font-family:K;src:url('{U(AQ.parent/'fontes/space-grotesk-700.woff2')}')}}"
      f"@font-face{{font-family:M;src:url('{U(AQ.parent/'fontes/space-mono-400.woff2')}')}}")
BG = {"A": "radial-gradient(ellipse 80% 60% at 50% 40%,#3a2350,#0A0A0C 75%)", "B": "linear-gradient(160deg,#996BB3,#3E2353)", "C": "#0E0B12"}
def png(nome, w, h, corpo, fundo):
    html = (f"<html><head><meta charset=utf-8><style>{FF}body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:{fundo};color:#E4CFF7;font-family:K;position:relative}}"
            ".k{font-family:M;letter-spacing:.25em;font-size:22px;opacity:.85}</style></head><body>" + corpo + "</body></html>")
    p = OUT / "_t.html"; p.write_text(html)
    subprocess.run(["node", str(AQ.parents[1] / "tools/html-to-png-exato.js"), str(p), str(OUT / f"{nome}.png"), str(w), str(h), "1", ""], check=True); p.unlink()
EV = {"A": ("FESTA DOS", "100 DIAS", "SÁBADO · 23H", "Só formandos e convidados"), "B": ("BAILE DO", "TERCEIRÃO", "SEXTA · 22H", "Traje: preto e roxo"),
      "C": ("CERIMÔNIA DE", "FORMATURA", "DEZEMBRO · 2027", "Colégio Mãe de Deus · Porto Alegre")}
for c, (t1, t2, q, obs) in EV.items():
    # convite 1080x1500
    png(f"{c}-convite", 1080, 1500,
        f"<div class=k style='position:absolute;left:70px;right:70px;top:70px;display:flex;justify-content:space-between'><span>TERCEIRÃO 2027</span><span>MÃE DE DEUS</span></div>"
        f"<img src='{U(T/(c+'-costas.png'))}' style='position:absolute;left:140px;top:150px;width:800px;height:820px;object-fit:contain'>"
        f"<div style='position:absolute;left:70px;right:70px;top:1030px;text-align:center'><div class=k>{t1}</div><div style='font-size:120px;line-height:1;color:#fff;margin-top:10px'>{t2}</div></div>"
        f"<div style='position:absolute;left:70px;right:70px;bottom:70px;border-top:2px solid rgba(228,207,247,.35);padding-top:26px;display:flex;justify-content:space-between'><span style='font-size:34px'>{q}</span><span class=k style='align-self:center;font-size:18px'>{obs.upper()}</span></div>", BG[c])
    # ingresso 1600x600 com canhoto
    png(f"{c}-ingresso", 1600, 600,
        f"<div style='position:absolute;inset:0;right:400px;padding:60px 70px'><div class=k>INGRESSO · {t1} {t2}</div><div style='font-size:96px;color:#fff;line-height:1;margin-top:40px'>{t2}</div><div style='font-size:34px;margin-top:30px'>{q}</div><div class=k style='position:absolute;left:70px;bottom:60px;font-size:18px'>Nº 0127 · {obs.upper()}</div></div>"
        f"<img src='{U(T/(c+'-frente.png'))}' style='position:absolute;right:430px;top:60px;width:420px;height:480px;object-fit:contain'>"
        f"<div style='position:absolute;right:0;top:0;bottom:0;width:400px;border-left:4px dashed rgba(228,207,247,.45);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px'>"
        f"<img src='{U(T/(c+'-frente.png'))}' style='width:250px;height:250px;object-fit:contain'><div class=k>Nº 0127</div></div>", BG[c])
# feed: 9 posts (3 por combinação)
FEED = [("A", "costas", "FALTAM", "100 DIAS"), ("A", "frente", "", ""), ("A", "costas", "VEM AÍ", "MOLETOM 27"),
        ("B", "costas", "BAILE DO", "TERCEIRÃO"), ("B", "frente", "", ""), ("B", "costas", "ÚLTIMO", "ANO."),
        ("C", "frente", "", ""), ("C", "costas", "OS", "FORMANDOS"), ("C", "frente", "TURMA DE", "2027")]
for i, (c, q, t1, t2) in enumerate(FEED, 1):
    txt = (f"<div style='position:absolute;left:0;right:0;bottom:80px;text-align:center'><div class=k>{t1}</div><div style='font-size:110px;color:#fff;line-height:1'>{t2}</div></div>" if t2 else "")
    png(f"feed-{i}", 1080, 1350, f"<div class=k style='position:absolute;left:60px;top:60px;font-size:18px'>@TERCEIRAO.MDD</div>"
        f"<img src='{U(T/(c+'-'+q+'.png'))}' style='position:absolute;left:120px;top:{120 if t2 else 200}px;width:840px;height:{880 if t2 else 950}px;object-fit:contain'>{txt}", BG[c])
print("ok")
