#!/usr/bin/env python3
"""Monta a versão site/app do jogo da ATO pra Vercel a partir de ../jogo/index.html (formato artifact).
Gera index.html (página completa + PWA + ranking geral ligado) e sw.js (cache offline com versão nova a cada build).
Rodar depois de qualquer mudança no jogo:  python3 ato-creative/app/build.py"""
import hashlib, pathlib, re
AQUI = pathlib.Path(__file__).resolve().parent
src = (AQUI.parent / 'jogo' / 'index.html').read_text(encoding='utf-8')
i = src.index('</style>') + len('</style>')
cabeca, corpo = src[:i], src[i:]
cabeca = re.sub(r'<meta name="claude:[^>]*>\n?', '', cabeca)
pwa = '''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, user-scalable=no">
<meta name="description" content="ATO Tour de Verão: 5 jogos em pixel art na Praia do Rosa. Vôlei na piscina, altinha, areia quente, trilha e surf. Bate o recorde e entra no ranking da festa.">
<meta name="theme-color" content="#e0283c">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="ATO Verão">
<meta property="og:title" content="ATO Tour de Verão">
<meta property="og:description" content="Bate essa se for capaz! 5 jogos em pixel art na Praia do Rosa.">
<meta property="og:image" content="/icones/icon-512.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="icon" type="image/png" href="/icones/icon-192.png">
<link rel="apple-touch-icon" href="/icones/apple-180.png">
<script>window.ATO_ONLINE = true;</script>
'''
sw_reg = '''<script>if ('serviceWorker' in navigator) addEventListener('load', () => navigator.serviceWorker.register('/sw.js').catch(() => { }));</script>'''
html = '<!doctype html>\n<html lang="pt-BR">\n<head>\n' + pwa + cabeca.strip() + '\n</head>\n<body>\n' + corpo.strip() + '\n' + sw_reg + '\n</body>\n</html>\n'
(AQUI / 'index.html').write_text(html, encoding='utf-8')
ver = hashlib.sha1((html + (AQUI / 'telao.html').read_text(encoding='utf-8')).encode()).hexdigest()[:10]
sw = (AQUI / 'sw.modelo.js').read_text(encoding='utf-8').replace('__VERSAO__', ver)
(AQUI / 'sw.js').write_text(sw, encoding='utf-8')
print('ok: index.html', len(html), 'bytes · sw.js versão', ver)
