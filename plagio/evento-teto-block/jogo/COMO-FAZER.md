# Vídeos em game do after Teto e Block

3 versões 9:16 (1080×1920, 20 s, 30 fps, trilha chiptune original), estética pixel nas cores do flyer.
- `v1-luta`: jogo de luta (insert coin → título → escolha seu B2B → VS → round da festa 23:30→06:00 → card de infos → continue? Sympla).
- `v2-plataforma`: Teto correndo por POA batendo em blocos da Block que soltam os B2Bs, chega no prédio do after → convidados coletados → Sympla.
- `v3-ritmo`: jogo de ritmo (escolha a música → pista com notas e combo, B2Bs no palco → resultado rank S com infos → Sympla).

Como gerar:
1. `python3 preparar.py` (retrato do flyer, logo Block em pixel) e `python3 preparar_fotos.py` (fotos do Teto em `fotos/` → recorte rembg → pixel na rampa do flyer).
2. `FRAMES=/tmp/x node render.js v1-luta 20` (Playwright, serve a pasta em http local para o canvas não ficar "tainted").
3. `FRAMES=/tmp/x ./montar.sh v1-luta luta 12.4:hit ...` (gera `trilha.py` + junta no `video/`).
Motor comum em `engine.js` (buffer 270×480 ampliado 4×, texto Press Start 2P por cima; a fonte não tem acento: escrever sem acento).
Sprite do Teto: gorro vermelho, óculos vermelho, camiseta branca e corrente (das fotos que o dono mandou).
