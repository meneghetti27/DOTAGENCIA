# Vídeos em game do after Teto e Block

3 versões 9:16 (1080×1920, 20 s, 30 fps, trilha chiptune original), estética pixel nas cores do flyer.
- `v1-luta`: jogo de luta (insert coin → título → escolha seu B2B → VS → round da festa 23:30→06:00 → card de infos → continue? Sympla).
- `v2-plataforma`: Teto correndo por POA batendo em blocos da Block que soltam os B2Bs, chega no prédio do after → convidados coletados → Sympla.
- `v3-ritmo` (a escolhida pelo dono, "mt foda"): jogo de ritmo (escolha a música → 3-2-1-GO → pista com notas e combo, B2Bs no palco →
  SOLO DO TETO + star power → FULL COMBO → resultado **rank BLOCADO** (pedido do dono) com infos → ingresso com carimbo SYMPLA).
  **Com a música do Teto** ("CULPA DO FUSO", Teto, WIU & Franco): o dono gravou a tela do YouTube e mandou; o áudio fica fora do repositório.
  O jogo está no andamento dela (172 BPM, `BPM` em `v3-ritmo.js`): menu + contagem em chiptune, a música entra em N0 junto com a 1ª nota
  (tempo forte = 0,777 s da gravação, achado com librosa), segue mais baixa no resultado/CTA. Efeitos de acerto percussivos
  (não brigam com o tom da música), arpejo dos marcos em fá# menor (tom da música), BLOCADO e carimbo por cima.
  `python3 trilha_ritmo.py FRAMES/v3-ritmo.notas.json saida.wav musica.wav 0.777 172.08` e depois ffmpeg com os frames.
  **28 s** (pedido do dono: "começo rápido demais" + "no final algo que fica uns 7 segundos"): escolha da música até 3,2 s
  (cursor passeia e confirma), contagem 3-2-1-GO de 2 em 2 tempos, gameplay 6,0→17,1 s, resultado até 21 s, **tela final parada
  de 21 a 28 s** (ingresso com data/hora/endereço legíveis; carimbo SYMPLA no canhoto para não cobrir as infos).
  A gravação só tem ~16 s com batida: a trilha usa 5 compassos a partir do tempo forte e depois repete os 2 últimos (corte no tempo forte).
  Sem a música: `video/v3-ritmo-chiptune.mp4` (versão anterior, 128 BPM, 20 s).

Como gerar:
1. `python3 preparar.py` (retrato do flyer, logo Block em pixel) e `python3 preparar_fotos.py` (fotos do Teto em `fotos/` → recorte rembg → pixel na rampa do flyer).
2. `FRAMES=/tmp/x node render.js v1-luta 20` (Playwright, serve a pasta em http local para o canvas não ficar "tainted").
3. `FRAMES=/tmp/x ./montar.sh v1-luta luta 12.4:hit ...` (gera `trilha.py` + junta no `video/`).
Motor comum em `engine.js` (buffer 270×480 ampliado 4×, texto Press Start 2P por cima; a fonte não tem acento: escrever sem acento).
Sprite do Teto: gorro vermelho, óculos vermelho, camiseta branca e corrente (das fotos que o dono mandou).
