# Gera dist/ (página completa para a Vercel) a partir do index.html no formato artifact.
# Uso: python3 ato-creative/jogo/build.py  → depois publicar a pasta dist/ (ver CLAUDE.md).
import re, os, shutil
aqui = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(aqui, 'index.html'), encoding='utf-8').read()
head_tags = []
for pat in [r'<title>.*?</title>', r'<meta name="claude:[^>]*>\n?', r'<link [^>]*>', r'<style>.*?</style>']:
    for m in re.findall(pat, src, flags=re.S):
        if 'claude:' not in m: head_tags.append(m.strip())
        src = src.replace(m, '', 1)
url = 'https://ato-pool-party.vercel.app'
desc = 'Vôlei na piscina em pixel art. ATO Tour de Verão na Praia do Rosa: arrasta pro lado, fica embaixo da bola e manda a cortada.'
head = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0d0d0d">
<meta name="description" content="{desc}">
<meta property="og:title" content="ATO Pool Party">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{url}/og.png">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/favicon.png">
''' + '\n'.join(head_tags) + '\n</head>\n<body>\n'
dist = os.path.join(aqui, 'dist'); os.makedirs(dist, exist_ok=True)
open(os.path.join(dist, 'index.html'), 'w', encoding='utf-8').write(head + src.strip() + '\n</body>\n</html>\n')
open(os.path.join(dist, 'vercel.json'), 'w').write('{ "cleanUrls": true }\n')
for f in ('og.png', 'favicon.png'):
    if os.path.exists(os.path.join(aqui, 'img', f)): shutil.copy(os.path.join(aqui, 'img', f), dist)
print('dist ok:', sorted(os.listdir(dist)))
