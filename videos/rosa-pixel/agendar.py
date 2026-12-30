"""PDF de agendamento para o Claude no Chrome (mesmo fluxo da Plágio).
Uso: python3 agendar.py "segunda 28/12/2026" agendar/ROSA.pdf chuva=17:00 entrada=18:05 ...
Outro dia no mesmo PDF: nome='12:10@quarta 30/12/2026'. Legenda vem de legendas.md (seção com `out/NOME.mp4`), capa de capas/NOME.jpg, vídeo pelo link público do GitHub."""
import sys, re, html, base64, pathlib, io
from PIL import Image
from playwright.sync_api import sync_playwright
E=html.escape; R=pathlib.Path(__file__).parent; dia,saida=sys.argv[1:3]; fila=[a.split('=') for a in sys.argv[3:]]; DIA={n:(h.split('@')+[dia])[1] for n,h in fila}; fila=[(n,h.split('@')[0]) for n,h in fila]
RAW='https://raw.githubusercontent.com/meneghetti27/DOTAGENCIA/claude/eloquent-pascal-5av48z/videos/rosa-pixel/out/'
sec={}
for b in re.split(r'^## ',(R/'legendas.md').read_text(),flags=re.M)[1:]:
    cab,corpo=b.split('\n',1); m=re.search(r'`out/(\w+)\.mp4`',cab)
    if m: sec[m[1]]=(cab.split(' · `')[0],corpo.strip())
for n,_ in fila: assert n in sec and (R/f'out/{n}.mp4').exists(),n
rows=''.join(f'<tr><td>{i}</td><td>{E(DIA[n])}</td><td><b>{h}</b></td><td>{E(sec[n][0])}</td><td>{n}.mp4</td></tr>' for i,(n,h) in enumerate(fila,1))
pg=[f'''<section><div class="tag">ROSA EM PIXELS · Praia do Rosa · agendamento · {E(dia)} · {len(fila)} Reels aprovados</div><h1>Agendar no Instagram</h1>
<div class="p"><b>Claude, este é o meu pedido:</b> segue as instruções deste PDF e agenda os {len(fila)} Reels no Instagram novo da <b>Praia do Rosa (ROSA EM PIXELS)</b>. Só nessa conta, nunca na @pixelspoa (Porto Alegre) nem na @plagio.zip. Lê tudo antes de começar, só confirma comigo a conta certa e, no fim, me mostra a tabela do que foi agendado.</div>
<h2>Instruções para o Claude no Chrome (leia tudo antes)</h2><ol>
<li>Abra <b>business.facebook.com</b> &gt; Planejador e escolha o Instagram da <b>Praia do Rosa (ROSA EM PIXELS)</b>. Antes do primeiro post, me diga qual @ está selecionado e espere eu confirmar. <b>NUNCA poste estes vídeos na @pixelspoa nem na @plagio.zip</b>. Se a conta do Rosa não aparecer na lista, pare e avise o usuário: não use outra no lugar.</li>
<li><b>Só Instagram.</b> Em "Publicar em", deixe só o Instagram da Praia do Rosa. Desligue Facebook e Story.</li>
<li>Veja no Planejador o que já está agendado ou publicado nos dias da tabela. O que já existir fica como está: não edite, não apague, não repita.</li>
<li>Os {len(fila)} posts são <b>Reels</b> (vídeo vertical 9:16, já com som). Não corte, não ponha filtro, música nem texto.</li>
<li>Baixe todos os vídeos primeiro, pelo link "Baixar vídeo" de cada página. Quando abrir a janela de escolher arquivo, peça ao usuário para selecionar o arquivo com o nome indicado.</li>
<li>Capa: escolha um quadro do próprio vídeo por volta de 2 segundos, igual à imagem da página. Se não der, siga sem capa.</li>
<li>Legenda: copie <b>exatamente</b>, com quebras de linha, emojis, fonte e hashtags.</li>
<li>Sempre <b>Agendar</b>, no horário de Brasília (GMT-3). Nunca "Publicar agora" nem "Impulsionar".</li>
<li>Se um horário já passou ou o site recusar por estar perto demais, use o próximo horário possível e mantenha pelo menos 20 minutos entre os posts, na mesma ordem. Todos têm que sair no dia da tabela: se algum não couber até 23:55 desse dia, pergunte antes.</li>
<li>Login, verificação, erro ou tela estranha: pare e pergunte. Na dúvida, não publique.</li>
<li>No fim, mostre uma tabela: hora, título, agendado agora ou já existia, e o que foi pulado.</li></ol>
<table><tr><th>#</th><th>Dia</th><th>Hora</th><th>Reel</th><th>Arquivo</th></tr>{rows}</table></section>''']
for i,(n,h) in enumerate(fila,1):
    b=io.BytesIO(); Image.open(R/f'capas/{n}.jpg').convert('RGB').resize((432,768),0).save(b,'JPEG',quality=88); t,l=sec[n]; u=RAW+n+'.mp4'
    pg.append(f'''<section><div class="tag">{i} de {len(fila)}</div><h1 class="q">{E(DIA[n])} às {h}</h1><h2>{E(t)}</h2>
<div class="g"><img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"><div><p><b>Conta: Praia do Rosa (não é a @pixelspoa nem a @plagio.zip)</b></p><p><b>Reels · só Instagram · Agendar</b></p><p>Arquivo: <b>{n}.mp4</b></p><p><a class="b" href="{u}">Baixar vídeo</a></p><p class="u">{u}</p></div></div>
<p><b>Legenda (copiar exatamente)</b></p><div class="l">{E(l)}</div></section>''')
css='''@page{size:A4;margin:11mm 14mm}body{font-family:Helvetica,Arial,"Noto Color Emoji",sans-serif;color:#111;font-size:10.5pt;line-height:1.4}section{break-after:page}section:last-child{break-after:auto}
.p{border:2px solid #15348a;background:#eef3ff;padding:10px 12px;margin:0 0 12px;font-size:11.5pt}.tag{font-size:9pt;color:#555}h1{font-size:28pt;margin:4px 0 8px}h1.q{font-size:22pt}h2{font-size:14pt;margin:0 0 10px}li{margin:4px 0}table{border-collapse:collapse;width:100%;margin-top:12px}td,th{border-bottom:1px solid #ccc;padding:2px 5px;text-align:left}
.g{display:grid;grid-template-columns:190px 1fr;gap:16px}.g img{width:190px}.b{display:inline-block;background:#15348a;color:#fff;padding:8px 14px;text-decoration:none;font-weight:bold}.u{font-size:8pt;color:#555;word-break:break-all}.l{white-space:pre-wrap;border:1px solid #bbb;padding:10px}'''
pathlib.Path(saida).parent.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if pathlib.Path('/opt/pw-browsers/chromium').is_file() else p.chromium.launch(); q=b.new_page(); q.set_content(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><style>{css}</style>{"".join(pg)}</html>'); q.pdf(path=saida,prefer_css_page_size=True,print_background=True); b.close()
print(saida,len(fila))
