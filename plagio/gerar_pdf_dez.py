"""PDF de agendamento dos aprovados de dezembro/2026 (Sonora Breck + semanas 4-6)."""
import json, html, base64, pathlib, urllib.parse, sys
E=html.escape; R=pathlib.Path(__file__).parent; DB=pathlib.Path(sys.argv[1])
def D(k): d=json.load(open(DB/f"{k}.json")); return d.get("data",d)
RAW="https://raw.githubusercontent.com/meneghetti27/DOTAGENCIA/claude/loving-franklin-c8o6kc/plagio/"
fila=[("evento-sonora-breck","sexta 04/12","17:00","FIXA","evento-sonora-breck/Post - sonora breck (video).mp4")]
for k,dia,h,sem in [("s4-post-93","quarta 09/12","11:25",4),("s4-post-94","quarta 09/12","18:50",4),("s4-post-96","quinta 10/12","19:45",4),
 ("s5-post-105","segunda 14/12","12:20",5),("s5-post-108","terça 15/12","20:15",5),("s5-post-109","quarta 16/12","12:45",5),
 ("s5-post-111","quinta 17/12","11:20",5),("s5-post-115","sábado 19/12","12:30",5),("s5-post-116","sábado 19/12","20:40",5),
 ("s5-post-117","domingo 20/12","11:50",5),("s6-post-125","segunda 21/12","12:10",6),("s6-post-128","terça 22/12","20:15",6),
 ("s6-post-142","quarta 23/12","12:50",6),("s6-post-137","domingo 27/12","11:50",6)]:
    n=k.split("-")[-1]; fila.append((k,dia,h,"FIXA" if n=="96" else "",f"semana-{sem}/drive/Post {n}.jpg"))
regra={"FIXA":"DATA FIXA: não mudar o dia.","":"Data sugerida; pode ajustar o horário dentro da faixa."}
rows="".join(f"<tr><td>{i}</td><td>{E(d)} · {h}</td><td>{E(D(k)['legenda'].split(chr(10))[0])}</td><td>{'VÍDEO (Reels)' if f.endswith('.mp4') else 'foto'}</td></tr>" for i,(k,d,h,r,f) in enumerate(fila,1))
pags=[f"""<section><div class="tag">@plagio.zip · agendamento · 04 a 27/12/2026 · {len(fila)} posts aprovados</div>
<h1>Agendar no Instagram<span>.</span></h1><h2>Instruções para o Claude no Chrome (leia tudo antes)</h2><ul>
<li>Abra <b>business.facebook.com</b> &gt; Planejador e confirme que a conta é <b>@plagio.zip</b>. Se não for, pare e pergunte.</li>
<li><b>SÓ INSTAGRAM, NUNCA FACEBOOK</b>: em "Publicar em" deixe só o Instagram @plagio.zip; desligue qualquer "compartilhar no Facebook" e "compartilhar no Story".</li>
<li>Nunca "Publicar agora" nem "Impulsionar". Sempre <b>Agendar</b>, horário de Brasília (GMT-3).</li>
<li>Antes, veja no Planejador o que já está agendado de 04 a 27/12: o que já existe fica como está (não editar, não apagar).</li>
<li>Post 1 (Sonora Breck) é <b>vídeo/Reels</b>, hoje 04/12 às 17:00. Se 17:00 já passou, pergunte ao usuário antes. Os outros são <b>post no feed com 1 foto</b>, recorte 4:5 original, sem filtro.</li>
<li>Arquivo: baixe pelo link "Baixar" da página do post; quando abrir a janela de escolher arquivo, peça ao usuário para selecionar.</li>
<li>Legenda: copie <b>exatamente</b> (quebras de linha e emojis, termina com 🐈‍⬛). Sem hashtags, local, música ou marcações.</li>
<li>Login, verificação, erro ou botão estranho: pare e pergunte. Na dúvida, não publique.</li>
<li>No fim, mostre uma tabela: dia, hora, título, se já estava agendado ou foi agendado agora, e o que foi pulado.</li></ul>
<table><tr><th>#</th><th>Quando</th><th>Post</th><th>Tipo</th></tr>{rows}</table></section>"""]
for i,(k,d,h,r,f) in enumerate(fila,1):
    x=D(k); link=RAW+urllib.parse.quote(f); vid=f.endswith(".mp4")
    capa=R/("evento-sonora-breck/capa-video.jpg" if vid else f)
    img=base64.b64encode(capa.read_bytes()).decode()
    pags.append(f"""<section><div class="tag">{i} de {len(fila)} · {E(x.get('assunto',''))}</div><h1 class="q">{E(d)} às {h}</h1>
<div class="grid"><img src="data:image/jpeg;base64,{img}"><div><p class="lab"><b>@plagio.zip · SÓ Instagram · {'REELS (vídeo)' if vid else 'Post no feed · 4:5'} · Agendar</b></p>
<p class="lab">Regra: {E(regra[r])}</p><p><a href="{link}">Baixar {'vídeo' if vid else 'imagem'}</a><br><span class="url">{E(link)}</span></p></div></div>
<p class="lab">Legenda (copiar exatamente)</p><div class="leg">{E(x['legenda'])}</div></section>""")
css="""@page{size:A4;margin:14mm}body{font-family:Helvetica,Arial,sans-serif;color:#111;font-size:10.5pt}section{page-break-after:always}
.tag{font:10pt monospace;color:#666;text-transform:uppercase}h1{font-size:30pt;margin:6px 0}h1 span{color:#d4202c}h1.q{font-size:22pt}
li{margin:3px 0}table{border-collapse:collapse;width:100%;font-size:9.5pt}td,th{border-bottom:1px solid #ddd;padding:4px;text-align:left}
.grid{display:grid;grid-template-columns:240px 1fr;gap:14px}.grid img{width:240px}.lab{color:#444}.url{font:8pt monospace;color:#777;word-break:break-all}
.leg{white-space:pre-wrap;border:1px solid #ccc;padding:10px;font-size:10pt}"""
pathlib.Path(sys.argv[2]).write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>'+"".join(pags)+"</body></html>")
print(len(fila))
