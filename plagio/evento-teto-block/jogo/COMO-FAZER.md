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

## Edição DJ SZIGO (funk) — `v3-szigo` (para o Szigo postar)
Pedido do dono: ênfase no Szigo, "ele é do funk", música dele e **sem tanta ênfase no Teto** (Teto fica só como uma faixa do line-up).
- Música: **"Salseiro"** (DJ SZIGO e outros), 130 BPM, gravação de tela do Spotify mandada pelo dono (fica fora do repositório).
  A introdução com voz (0–4,63 s da gravação) toca na escolha do baile e na contagem; **o grave cai em N0 junto com a 1ª nota**.
  Depois de 23,09 s da gravação repete os 2 últimos compassos. `python3 trilha_szigo.py FRAMES/v3-szigo.notas.json saida.wav salseiro.wav 4.632 130.02`.
- Jogo (`v3-szigo.js`, cópia adaptada do v3): "ESCOLHA O BAILE", P1: DJ SZIGO, "SALSEIRO - DJ SZIGO / BPM 130 - MODO FUNK", evento "AFTER RAP IN CENA";
  contagem 3-2-1-VAI! com **Szigo B2B Coppetti** entrando dos lados; notas no **tamborzão** (semicolcheias 3-3-2); **paredão de som** pulsando
  dos dois lados da pista; faixa "NO PALCO AGORA / SZIGO & COPPETTI" abre a pista; "SEQUENCIA DO SZIGO!" + "AUMENTA O GRAVE" no lugar do solo;
  "GRAVE NO TALO" no lugar de star power; rank BLOCADO; final de 7 s com Block no topo, ingresso "SZIGO B2B COPPETTI" no canhoto, Szigo + Coppetti e "SZIGO CONVIDA".
- Fotos: `fotos/szigo-bone.jpg`, `fotos/szigo-carro.jpg`, `fotos/coppetti.jpg` (recorte do print do Instagram dela) →
  `python3 preparar_fotos.py fotos/szigo-bone.jpg s-bone ...` (Coppetti com gama 0.8 porque a roupa é escura: `c-rosto`, `c-dj`).

## v4 · "CORRIDA PRO AFTER" — edição DJ SZIGO (a v3-szigo foi reprovada: "não curti, faz uma muito melhor, diferente dessa")
`v4-corrida.js` + `trilha_corrida.py` → `video/v4-corrida-szigo.mp4` (28 s). Jogo de corrida pseudo-3D (estrada linha a linha, curvas, sol nascendo,
skyline com a chaminé do Gasômetro), carro rebaixado com **porta-malas aberto e dois subwoofers** pulsando, placa SZIGO.
- 0–1,4 s título "DJ SZIGO / CORRIDA PRO AFTER" · 1,4–2,8 s PILOTO DJ SZIGO × COPILOTO COPPETTI (o B2B vira dupla de rally) ·
  2,8–4,6 s semáforo PREPARA-3-2-1 nos tempos da música · **VAI! em 4,632 s = o grave da "Salseiro" caindo** (a música toca desde o início).
- Postes passam em cada tempo; ultrapassa os carros do line-up (nome em cima de cada um, Teto é só mais um) e a posição vai de 7/7 a 1/7;
  Coppetti grita as falas pelo rádio ("PASSA ELE!", "DIREITA FORTE!", "SEGURA O GRAVE...", "SOLTA O NITRO!!"); na pausa do grave carrega o NITRO
  e na volta dele (12,02 s) entra o nitro com pórticos de luz em cada tempo; relógio 23:30 → 06:00 com o céu amanhecendo.
- Chegada na faixa "CHEGADA / GASPAR MARTINS 242" em 17,55 s → PRIMEIRO LUGAR → painel com piloto/copiloto/data/hora/destino e **RANK BLOCADO** (19,40 s)
  → **tela final de 21,25 a 28 s**: Block, AFTER RAP IN CENA, data/hora/endereço, line-up completo com SZIGO B2B COPPETTI em destaque, INGRESSOS NO SYMPLA, carro parado, Szigo + Coppetti, "SZIGO CONVIDA".
- `FRAMES=/tmp/x node render.js v4-corrida 28` · `python3 trilha_corrida.py saida.wav salseiro.wav 4.632 130.02` · ffmpeg junta.
