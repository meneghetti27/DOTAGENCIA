# Moletom Terceirão (cliente: turma de 3º ano)

- **Moletom PRETO.** O roxo `#996BB3` (amostra em `referencias/cor-do-moletom.jpg`) é a **cor principal das artes**, não do tecido.
- O trabalho é a **identidade visual do terceirão** (gráficos), **não** montar no moletom: mockup foi descartado pelo dono.
- **Pedido da turma**: referências são **só pras letras**; **sem animal/personagem**; **grafite, não pixação**.
- Estilo escolhido pra 1ª rodada: grafite "bolha" (throw-up): letras Bagel Fat One sobrepostas e giradas,
  contorno preto, 3D roxo-escuro, linha externa no acento, recheio branco com metade de baixo no acento
  (onda + bolhinhas + brilho), escorridos, til desenhado à mão, brilhos de 4 pontas.
- Testado e descartado: estilo bloco com listras (Bungee/Titan): ficou ilegível ("TED CEI DÃO").
- Peças: costas (TER/CEI/RÃO + ano), peito esquerdo ("3" com capelo), manga (ano na vertical),
  forro do capuz (nomes em letra de tag, Sedgwick Ave Display — hoje com nomes de EXEMPLO).
- Paletas (`PALETAS` em gerar.py): `principal` (branco + roxo + 3D uva #4B2C63), `contorno-branco`, `1cor-roxo`, `1cor-branco`.
  Nas versões de 1 cor, o preto da arte = tecido (sem tinta).
- Peças: logo-principal, logo-horizontal, simbolo-3, ano-vertical, estampa-nomes + `artes/painel-identidade.png` (painel.py).

## Gerar
```
python3 gerar.py [principal contorno-branco 1cor-roxo 1cor-branco]  # artes/<paleta>/*.svg + *.png transparentes
python3 previa.py artes/<paleta> saida.jpg                          # prévia no preto
python3 painel.py                                                   # painel da identidade
```
Nomes do forro: lista `NOMES_EXEMPLO` em `gerar.py`. Ano: "2027" em `versao_bolha` e `versao_manga`.
Ajuste de letras: lista `jit` (dx, dy, tamanho, giro por letra) em `versao_bolha`.

## Rodada 2 (dono: "muito feio extremamente") → 10 modelos de escrita
- A identidade com Bagel Fat One (fonte do Google) foi **reprovada**. Usar fontes de grafite de verdade (dafont, categoria graffiti).
- Escola: **Mãe de Deus**. Ano: **2027** (confirmado).
- `python3 modelos.py` → `modelos-escrita/01..10-*.png` + `todos.jpg`. Fontes em `fontes/dafont/`.
  Mesmo acabamento em todos (degradê roxo, contorno preto, linha branca, 3D uva) pra comparar só a letra.
- Fontes demo (decipher, spoken, dunker, splatink, polemic, urban_hustle) trocam números por marca d'água: não usar.
- Licença: a maioria das fontes do dafont é grátis só pra uso pessoal; moletom vendido pede licença comercial do autor.

## Rodada 3 — favoritos + 20 novos
- **Favoritos do dono (salvos em `modelos-escrita/favoritos/`)**: 01 Bloco clássico (beat_mark), 02 Bolha (urban_blocker),
  04 Bloco gordo (graffiti_youth), 09 Old school (grime_slime). Gosto: letra **gorda, legível, bloco/bolha**.
- `python3 modelos.py 2` → 20 novos modelos numerados 11–30 em `modelos-escrita/rodada2/` (+ `todos.jpg`).
- Fonte .otf/.ttf: conferir a extensão real em `fontes/dafont/` (fonte que não carrega vira serifada no PNG).

## Rodada 4 — escolhidas 12, 26, 29 → arte das costas
- Escolhidas: favoritos 01, 02, 04, 09 (rodada 1) **e** 12, 26, 29 (rodada 2) — NÃO descartar os anteriores quando ele escolher novos.
- Dono escolheu **12 Wild leve (break_rebel)**, **26 Bloco inclinado (street_shade)**, **29 Bloco pesado (thomas_2)** (também em `favoritos/`).
- `python3 costas.py` → `costas/<n>-<fonte>.png` (1500×1800 no preto) + `-transparente.png` + `comparar.jpg`.
  Cada linha (TER/CEI/RÃO) é medida pelo desenho real da letra (canvas measureText) e tem ~860 px; 2027 e MÃE DE DEUS centralizados embaixo.
- Til da break_rebel vira bolha preta: `til=True` em ESCOLHIDAS desenha um til grafitado à mão por cima do A.

## Rodada 5 — kit da identidade nos 7 favoritos
- `python3 identidade.py [n ...]` → `identidade/<n>-<fonte>/` com horizontal, peito (3 + capelo), manga (2027 vertical),
  forro (nomes de EXEMPLO em `NOMES`), tudo transparente, + `painel.jpg`; `identidade/todos.jpg` junta os 7.
- Lições: medir com canvas só depois de `document.fonts.load('300px G')` (senão mede a fonte errada);
  camadas com `padding:0 .5em; left:-.5em` pro degradê cobrir a ponta de letra inclinada;
  `tools/html-to-png-exato.js` recorta a janela exata (fullPage aumentava a imagem).
- **Mesmo plano (dono pediu):** as 3 linhas viram um adesivo só: todas as camadas brancas atrás, depois pretas, depois roxo (z-index por camada, rotação em cada camada, sem camada por linha). Nunca uma linha com contorno por cima da outra.

## ✅ ESCOLHIDA: 04 Bloco gordo (graffiti_youth.otf)
Arte final em `identidade/04-graffiti_youth/` + `costas/04-graffiti_youth*.png`. Til à mão menor (0.40 da fonte), entre CEI e RÃO.
Pendente: lista de nomes real (forro) e PDF completo.
- Ajuste: RÃO centralizado (LINHAS dx pequenos) e til novo: forma gorda preenchida com o mesmo acabamento das letras, num respiro entre CEI e RÃO (o til de traço fino foi reprovado: "horrível").
- **Só mexer no que o dono pediu.** TER (-5°, -15) e CEI (-3°, +15) estão aprovados; o ajuste de centro é só no RÃO (-5°, +20).
- RÃO posição aprovada: 12 das 20 (dx 140). Espaçamento CEI↔RÃO: 20 opções em `costas/rao-espaco/` (GAP 0.00–0.38, passo 0.02) aguardando escolha.
- Espaço CEI↔RÃO aprovado: opção 2 (GAP 0.02). Tils: 30 opções em `costas/tils/` (`tils.py`, lista V), aguardando escolha.

## PDF editável (Illustrator)
`python3 exportar_pdf.py` (o PDF do cairosvg abre EM BRANCO no Illustrator: usar o PDF do Chromium via `tools/svg-to-pdf.js`, + SVG e EPS) → `pdf/terceirao-costas-editavel.pdf` (1 página por til: 30 a 72%, 26 a 85%) + SVGs. Tudo vetor (letras em contorno via harfbuzz+fontTools, posições lidas do layout do navegador), grupos por camada; strokes editáveis; fundo preto num grupo pra apagar.
- Favoritos do 2027 salvos em `costas/ano-favoritos/`: 40 estilos nº25 (à direita) e nº30 (27 grande), e emendado nº25. Nenhum fechado ainda.
- Favorito do dono no ano: emendado nº25. Testando o "40 estilos 25" menor em 30 posições: `costas/ano25-menor/`.

## Mídia kit (PDF)
- Favoritos do ano (dono apagou 40-estilos 25 e 30): `costas/ano-favoritos/` = emendado 25 (**arte principal**) + novos 01, 03, 07, 11, 19, 22, 23, 30.
- `python3 midiakit.py` → `midiakit/terceirao-2027-midia-kit.pdf` (7 págs: capa, principal, variações no preto, preto×negativo,
  negativo principal, variações em negativo, cores e fontes) + `midiakit/png/` (cada variação: fundo-preto, transparente, negativo, negativo-transparente).
- Negativo = pra fundo claro: inverte só os neutros (branco↔preto), roxos ficam; feito sobre o recorte transparente (senão a vinheta vira cinza).
- Correções: apóstrofo do '27 removido (caía no pé do R); negativo agora é desenhado nativo (`favoritos.py`), não invertido pixel a pixel (a inversão sujava o brilho e deixava o contorno fraco).
- Buracos das letras (R, A, O, 0) **brancos** com linha preta fina em volta (dono pediu): `favoritos.py` acha as contraformas pela máscara do recheio e pinta de branco.

## ✅ VERSÃO FINAL (dono: "salve todas essas versões, elas serão as finais")
Tudo em **`final/`**:
- `terceirao-2027-manual-de-marca.pdf` (10 págs: capa, conceito, arte principal, mockup, variações, negativo, cores, tipografia, aplicações, bom uso) — `python3 marca.py`
- `arte-principal/` (transparente + fundo preto), `variacoes-ano/` (8), `negativo/`, `vetor/` (SVG/PDF/EPS das letras)
- `aplicacoes/`: **mockup em FOTO real** (`mockup_foto.py`, foto do dono em `referencias/mockups/`) + story, adesivo, faixa, ingresso (`aplicacoes.py`).
- ❌ Moletom/camiseta desenhados em vetor foram reprovados ("muito ruim"): sempre usar foto real de mockup.
- Mídia kit anterior continua em `midiakit/`.

### Como o mockup em foto é feito (`mockup_foto.py`)
1. Foto do mockup (vinda do dono) em `referencias/mockups/`, ampliada 4× (Lanczos + nitidez).
2. Arte = `midiakit/png/integrado-25-transparente.png`, recortada no conteúdo e com **margem de 6% em volta**
   (sem margem a deformação puxa pixel de fora e **corta o topo do TER** — erro já cometido).
3. Sombreamento: luminância local da foto (borrada) ÷ mediana do tecido multiplica a arte → dobras e luz do pano.
4. Deformação leve pelo gradiente do relevo (`desloc` ≈ 0,6×K; mais que isso entorta o MÃE DE DEUS).
5. Grão de tinta + 96% de opacidade; alpha só onde é tecido (luminância < 150, erodido) → nada vaza pro fundo branco.
6. Costas: centro (468,200)×K, largura ≈143×K. Peito: (213,128)×K, largura ≈38×K. Coordenadas da foto original 661×360.

## ⭐ BRAND BOOK PREMIUM (`final/terceirao-2027-brandbook.pdf`, 26 págs) — `python3 manual_premium.py`
Estrutura de brand book de marca grande: capa, índice, 5 capítulos com divisória roxa + pattern (Essência, Marca, Cor & Tipo,
Linguagem, Aplicações), manifesto ("A gente não pichou a escola. A gente assinou."), construção/área de proteção (x = altura do 27),
versões (principal, negativo, 1 cor branco/roxo), símbolo 27, tamanhos mínimos, paleta com HEX/RGB/CMYK/PMS aprox., proporção 60/25/10/5,
tipografia (Graffiti Youth + Inter + Space Mono), elementos, estampa corrida, 6 usos incorretos, aplicações, contracapa.
- Peças novas: `final/simbolo/` (27 sozinho), `final/versoes-1cor/`, `final/padrao/estampa-corrida-27.png` (`derivados.py`).
- Mockups em foto: moletom (foto do dono) + **camiseta e boné gerados no ElevenLabs** (`gemini-3.1-flash-lite-image`, 206 créditos cada;
  `bytedance-seedream-5-pro` custa 818). Fotos em `referencias/mockups/`, aplicação em `mockups_ia.py`.
- Impressos/digital (`aplicacoes.py`): story, adesivo, faixa, ingresso, posts do feed, credencial, convite.

## ⭐ BRAND BOOK v2 — editorial/conceitual (dono: "muito mais premium, profissional, conceitual, com profundidade")
`python3 brandbook_v2.py` → `final/terceirao-2027-brandbook.pdf` (36 págs). Substitui o v1 (`manual_premium.py` fica como histórico).
- Narrativa em 5 capítulos: **I O Muro** (manifesto, valores Atitude/União/Legado, território) · **II A Tag** (processo 150→30→7→1,
  ajuste fino, assinatura, anatomia com 9 marcações, close, construção, versões, símbolo, mínimos) · **III A Cor** (roxo full-bleed,
  paleta HEX/RGB/CMYK/PMS, equilíbrio 60/25/10/5) · **IV A Voz** (tipografia, tom de voz com frases, pattern, elementos, 6 usos proibidos)
  · **V A Rua** (moletom, camiseta, boné em foto sangrada; impressos; digital; calendário do ano) + contracapa "até o último sinal."
- Linguagem: grão SVG em todas as páginas, Inter Black + Playfair Italic (citações) + Space Mono (rótulos) + Graffiti Youth;
  divisórias com luz roxa + pattern 27 a 7% (NÃO usar foto do boné de fundo: aparecia o boné repetido).
- Anatomia: pinos em coordenadas reais da arte (px da arte 1503×1800), não chutar porcentagem.

## ⭐ Imagens premium / key visuals (dono: "imagens mais profissionais, profundidade, gradiente, premium")
- **3D real** em `render3d/` (three.js 0.170, `cena.html` + `node shot.js "query" out.png W H`, sem servidor: Playwright intercepta
  `http://cena.local/`). Modos: `slab` (adesivo grosso 2.5D da arte/27), `caneca` (`gira=3.1416`), `botton` (`tg=-1.5708`).
  Garrafa ficou distorcida (UV do lathe): não usar.
- `python3 keyvisuals.py` → `final/keyvisuals/`: kv01 herói (2027 atrás da assinatura 3D), kv02 ÚLTIMO ANO + 27 3D com reflexo,
  kv03 caneca, kv04 bottons, kv05 moletom recortado com TURMA 27 atrás, kv06 dois celulares com wallpaper; posts 1080×1350
  (ÚLTIMO ANO., CHEGOU., FALTAM 200) no estilo dos posts da dot: título gigante em degradê atrás do objeto, holofote, névoa,
  partículas, vinheta, grão, frase de 1 linha com virada em roxo.
- Títulos com acento: `padding-top:.14em` no texto com background-clip (senão o acento some).
- Brand book v2 agora com 43 págs (key visuals sangrados no capítulo V).

## Rodada "mais visual, menos texto" (dono)
- **Sem "MÃE DE DEUS" embaixo do TERCEIRÃO** (favoritos.py esconde `.esc`). Reprocessar tudo: favoritos → midiakit → marca → derivados → mockups → render3d → keyvisuals → aplicacoes → brandbook_v2.
- **Pattern 27 removido** ("não faz sentido"): não usar estampa corrida em lugar nenhum.
- **Boné excluído** ("horrível"). Peito do moletom mais à esquerda (cx=197).
- **Caneca branca** = arte NEGATIVO (`cor=%23F2EEF5`), preta = arte principal.
- Brand book: parágrafos escondidos (`.t{display:none}`), só títulos + imagens. 49 págs.
- Novas cenas premium (kv07–kv15): canecas preta+branca, chaveiro acrílico 3D, kit de adesivos 3D com desfoque,
  capa de celular, caderno, pulseiras do baile, letreiro neon 27, telão da formatura com plateia, bandeira da turma.

## ⭐ BRAND BOOK v3 — institucional (`python3 brandbook_v3.py`, 29 págs). v1/v2 ficam como histórico.
Dono reprovou: textos de "muro / a gente não pichou", capa escura, páginas de processo (150 fontes, ajuste fino), til/close,
espaço pra respirar (construção), voz, brilhos/figurinhas, bottons, celular, posts, chaveiro, caderno, bandeira, boné.
Estrutura atual: capa em **degradê roxo com letra branca** (logo 1 cor branco) · sumário · 01 Marca (assinatura, logo 3D, versões,
símbolo, mínimo, não fazer) · 02 Cores (cartões em degradê com sombra + proporção) · 03 Tipografia (Graffiti Youth + Inter) ·
04 Aplicações (moletom cena + foto, camiseta, 4 adesivos colados em superfície real, kit 3D, canecas, pulseiras 3D, impressos, neon, telão) · contracapa.
- **BUG corrigido:** PNG transparente da arte tirava o contorno preto (chroma key no preto). Agora `favoritos.py` renderiza sem fundo.
- **Adesivos colados** (`adesivo_cenas.py`): texturas Poly Haven 2K (`referencias/texturas/`), recorte branco, relevo da superfície,
  sombra, perspectiva; brilhos da arte removidos (`sem_brilhos`). 3D usa `render3d/img/arte-sb.png` (sem brilhos).
- Moletom: costas menor (larg 112×1.12). Camiseta: estampa no peito à esquerda de quem olha.
- **Revisar TODAS as páginas em tamanho grande antes de enviar** (dono cobrou logo cortado na pág. 28 do v2).
- Pendente: 5 mockups de moletom diferentes — precisa de foto (dono manda) ou créditos ElevenLabs.
- Mockups nas fotos do dono: **só o close (dono-2) ficou aprovado**. Remoção de estampa em foto de preview com JPG baixo/estampa grande deu resultado quebrado (True Romance ficou com manchas e logo flutuando: dono reclamou). NÃO entregar sem olhar cada um em tamanho grande. Melhor caminho: PSD/foto lisa.

## ⭐ BRAND BOOK v4 — estilo apresentação moderna (`python3 brandbook_v4.py`, 21 págs)
Referência do dono: deck "MKT Digital" (escuro com brilho roxo embaixo/canto, faixa de letreiro no topo, pílula ○ rótulo,
título Space Grotesk em 2 tons — 2ª linha lilás #B88FD6, texto curto, botão com ↗, cartões de vidro com número em quadrado,
objetos 3D flutuando com desfoque, rodapé com logo branco + @, texto vertical "○ Turma 2027" na lateral).
- Dono cobrou: **ter explicação curta em cada página** (v3 sem texto foi reprovado) e **não mudar o que ele não pediu**
  (camiseta voltou pra arte grande na frente, um pouco à esquerda: cx=670).
- Texto com degradê via background-clip gera caixa/linha no PDF: usar cor sólida.
- @terceirao.mdd é placeholder (trocar pelo @ real da turma).

### v4 — ajustes aprovados/pedidos (dono: "muito melhor, salve isso")
- **Logo só aparece na pág. 3 (revelação)**: capa sem logo (círculos + orbe de luz), rodapé sem logo nas págs. 1–2.
- Versões 1 cor: contorno preto **e sombra uva** viram vazio (`derivados.py`, limiar max<110) — antes empastava.
- "Não fazer" vai **perto do fim** (antes do obrigado). Telão removido. Fim = "Obrigado pela atenção."
- Capa das aplicações = mosaico de cartões inclinados com as aplicações reais.
- Moletom: costas mais alto (cy=178), peito esquerdo de quem veste (cx=224, cy=120 na foto 661×360).
- Camiseta grande aprovada ("show") + **versão time** (assinatura pequena no peito): `camiseta-time.png`.
- Close: **cordões do capuz por cima da arte** (traçados à mão, preenchidos com o próprio cordão onde havia letra antiga;
  textura do tecido devolvida na área apagada).
- Pulseiras sem se cruzar (espaçamento 3). Cartela de adesivos refeita (`kits.py`): meio-corte, frases da turma.
- Kit da formatura refeito em flat lay (envelope com lacre 27, convite frente/verso, ingresso, crachá, adesivo).
- **Convites de festa** (Graffiti Youth + Space Grotesk): festa, baile 27, 100 dias, último sinal → `final/convites/`.
- Páginas de aplicação: cartão 16:9 (1090×613) mostra a cena inteira; close em cartão quadrado.
- Camiseta time: escudo no peito com ~10 cm reais (larg=125 px na foto 1376), não miniatura (dono: "tenha noção da realidade").
- **PDF agora é montado a partir de imagens de cada página** (screenshot 1.5x → PDF via Pillow): o PDF vetorial do Chromium gerava riscos/retângulos de sombra no leitor do iPhone por causa de blur/drop-shadow. Adesivos em superfície: grade 2×2 de cenas 16:9 inteiras (nada colado na borda).

## ⭐ Versão com MOTION (site de rolagem) — https://claude.ai/artifact/94aMUkTkiveophiTZtuTdX
Fonte: `motion/src.html` (a fonte Graffiti Youth entra em base64 no lugar de `__FONTE__` → `motion/index.html`), imagens em `motion/img/`.
Mesma linguagem dos sites (webclinic): Lenis (rolagem suave) + GSAP ScrollTrigger. Cenas: intro com contador 00→27, título entrando
palavra por palavra, orbe girando, manifesto que acende palavra a palavra, **revelação presa** (2027 gigante + logo saindo do desfoque),
versões e aplicações na **horizontal presas no scroll** (parallax dentro dos quadros), 27 girando, cores que expandem no hover,
alfabeto embaralhando, convites abrindo em leque, cursor próprio, botão magnético, cartão com tilt 3D, grão animado e partículas.
Republicar: mesmo `file_path` com `root=motion` e a lista de `img/*` em `files`.
- **Versão offline**: `final/terceirao-2027-apresentacao-offline.html` (6 MB, um arquivo só: GSAP/ScrollTrigger/Lenis, fontes e imagens embutidos em base64). Abre com duplo clique, sem internet. Testado com rede desligada.
- Dono: "essa animada não gostei muito" → manter a **apresentação estática (PDF)** como oficial. Versão com motion fica só como histórico.

## OPÇÃO 2 do moletom (mesma turma) — letra GROOVY
Dono: mesma escrita (TER/CEI/RÃO + 27) e mesmas cores (preto + roxo), letra retrô/groovy. Refs: moletom DNY "TERCEIRÃO" bolha,
camiseta/moletom off-white roxo (planeta, smile derretendo, xadrez, globo, estrelas na manga), alfabetos "Staying Alive"/"Groovy".
- `python3 opcao2_letras.py` → `opcao2/letras/` (12 fontes de `fontes/groovy/`, retas, sem giro). Cursivas descartadas (ilegíveis).
- Acento sumia (bolinha preta): span da linha com `top:-.35em;padding-top:.35em` pro degradê cobrir o til.
- **Opção 2 refeita (dono: "horrível, compare com as referências")**: as refs são **serigrafia chapada de 1 cor**, sem contorno branco,
  sem sombra 3D e sem degradê. As letras ficam empilhadas, centralizadas e apertadas, e "pulam" (onda na linha de base).
  O ano vai pequeno embaixo, em sem serifa pesada, com brilhos na mesma cor. `python3 opcao2_flat.py` → `opcao2/flat/`.
  A versão com acabamento de adesivo (`opcao2/letras/`) foi reprovada.
- **Opção 2, composição igual às refs** (`python3 opcao2_comp.py [fonte]` → `opcao2/comp/<fonte>/`): peito (palavra + 2027 + brilho),
  **costas A** (palavra grande + anel atravessando + planeta + smile derretendo + estrela xadrez + brilhos), **costas B**
  (globo + TERCEIRÃO numa faixa + 2027 + xadrez), manga com estrelas descendo; mockups `mockup-A/B.png`.
  Fontes testadas: groovy_orange, masa_groovy, groovy_clouds. Entrelinha -.04em (mais apertado o til some no CEI).
- Opção 2: dono quer **só a letra** (sem planeta/smile/globo/xadrez/brilhos) e **apresentada como a arte da opção 1** (fundo escuro com brilho), **não no moletom**. `python3 opcao2_letra.py` → `opcao2/so-letra/` (12 fontes, PNG com fundo + transparente).
- Opção 2 "tamanhos errados": as linhas não podem ser esticadas cada uma pra mesma largura nem ter escala/giro por letra. Agora as 3 linhas usam o mesmo tamanho de fonte, centralizadas, com o ano embaixo.
- Opção 2: escolhidas 1/3/8 (groovy_orange, masa_groovy, retro_groovy). Linhas com a **mesma largura** (scaleX), respiro de .14em antes do RÃO pro til não grudar no CEI.
- Opção 2: **sem o 2027** por enquanto (dono: "tá horrível, tira, depois a gente vê").
- Opção 2 estilo ref "Groovy" (`python3 opcao2_3d.py` → `opcao2/groovy3d/`): recheio lilás #E4CFF7, contorno e sombra 3D longa sólida em roxo #996BB3 (no fundo preto a sombra escura sumia, então invertemos os tons da ref).
- Opção 2: **escolhida a 02 (masa_groovy)**; manter as 3 (chapada e 3D). PDF: `opcao2/terceirao-opcao2-versoes.pdf`.
- Opção 2: RÃO colado no CEI (sem respiro extra entre as linhas; letter-spacing normal). Dono: "RÃO longe do CEI", não do Ã.
- Opção 2 = **02 com borda (3D)**. 20 variações de logo estilo ref "Groovy" (`python3 opcao2_logo.py` → `opcao2/logo/`): cores, sombra (comprimento/direção), contorno, inclinação, entrelinha encaixada, contorno externo.
- Favoritos do logo da opção 2: 02, 04, 07, 09, 17, 20 → `opcao2/logo/favoritos/`.
- Opção 2: favoritos com **2027 pequeno** no mesmo estilo (sombra 40% do tamanho, centralizado): `python3 opcao2_logo_ano.py` → `opcao2/logo/com-ano/`.
- 2027 da opção 2: números da **Cherry Bomb One** (o 7 da masa_groovy é menor que os outros dígitos), 200px, sombra 50%.

### Opção 2: ano (2027)
- Cherry Bomb pequeno reprovado ("não combina"). 8 jeitos testados no logo 20 em `opcao2/logo/ano-opcoes/` (`opcao2_ano_opcoes.py`); aguardando escolha.

### Opção 2: 40 logos groovy (motor novo)
- `opcao2_motor.py` (curvas por letra, camadas 3D/listras/eco/neon) + `opcao2_groovy40.py` -> `opcao2/logo/groovy-curvas/` (A = curvadas, B = bem diferentes). Til do Ã some se a linha RÃO encostar no CEI: dar +0.1em de espaço.
- Mais 40 (C01–C40): `opcao2_groovy40c.py` combina fonte × curva × acabamento × layout × cor. Fontes retiradas por quebrarem: your_groovy, retro_boldy (pontas), chemy.

### Opção 2: script groovy anos 70 em onda (ref stickers Discover/Groovy/Funky)
- `opcao2_wavy.py` -> `opcao2/logo/wavy/D01..D40`. SVG textPath (cursiva continua ligada) + sombra sólida deslocada. Fontes script em `fontes/script/` (npm @fontsource). Melhores: brudy_retro, magic_retro, shrikhand. Ano sempre em shrikhand (7 claro). Palavra curta (Ter/cei/rão) sem onda, só arco leve, senão as letras se separam.
- Ref "The Groovy Script": `opcao2_gscript.py` (100 modelos G001-G100 em `opcao2/logo/gscript/`), palavras em cores diferentes num bloco escuro único (contorno + extrusão) e textura de tinta falhada (feTurbulence; atributos do filtro SEMPRE entre aspas, senão `result=n/` quebra). 30 melhores em `opcao2/logo/top30/`.

## Opção 3 (estilo merch vintage, ref "Workation / Business & Coffee")
- `opcao3_arte.py` -> `opcao3/`. Script grande (Norican), "Turma & 2027" (Grand Hotel + & Yellowtail), prédio em linha desenhado à mão em SVG inspirado na foto do colégio (blocos brancos + árvores + tabela de basquete), linhas em Space Mono. 1 cor (roxo ou lilás) + versão de peito.
- Cidade/endereço do colégio NÃO confirmados: não colocar endereço sem o dono confirmar.
- v4 (`opcao3_capelo.py` -> `opcao3/v4/`): composição compacta igual à ref + vetor de linha no meio (capelo + diploma com fita + estrelinhas), ideia do dono. Desenho do prédio reprovado ("muito ruim").
- v5 (`opcao3_v5.py` -> `opcao3/v5/`): costas no esquema da ref (escudinho no lugar do "&", como a placa AC) + FRENTE = escudo redondo estilo clube (pedido do dono) com as mesmas escritas.
- Ícones SVG feitos no código (30 opções em `opcao3/meios/`) REPROVADOS: "extremamente feios". O que funciona: ilustração em gravura/traço de verdade (`opcao3/gravura/`, fotos de banco convertidas em 1 cor). Atenção: são imagens de banco (alamy/dreamstime/getty) -> para produção, licenciar ou gerar própria com IA.
- Combinação A (final-escolhas/): costas = arte 10 alinhada, cei maior, linhas coladas, textura gasta, 2027 lilás pequeno e curvado embaixo (posição P08). Frente = arte 12.
- Brand book (`brandbook_v4.py`, 32 págs) agora tem as combinações A/B/C: abertura + por combinação (artes costas/peito, moletom, camiseta+boné). Mockups: `final-escolhas/mockups_combos.py`.
- Aplicações extras A/B/C (`final-escolhas/aplicacoes_premium.py`): adesivos de vinil em superfícies reais (C em vinil ESCURO: traço lilás some no branco) + stories. Brand book agora 36 págs.
- Mais aplicações A/B/C (`final-escolhas/impressos_combos.py`): convites, ingressos com canhoto, feed 3x3. Brand book 39 págs.
- Versão aprovada 07/12 (`final-escolhas/gerar_final.py`): A = G06 (lilás + borda branca); B = costas com ’27 no acabamento do logo (7 da fonte é menor: scale 1.2 + translateY .07em); C = costas Terceirão/2027 reto Satisfy + capelo, redondo com 2027 e capelo com diploma. Anteriores em `final-escolhas/descartadas/` e numa página do brand book. Prancheta de votação na penúltima página. Brand book 41 págs.
- Opção 4 (14/12): código não chegou no nível das refs rabiscadas (dono: "nada a ver"). Gerado no Canva (generate-image com a ref como imagem): junto = media MAHdvTCQEXg, sílabas = MAHdvaTWl1g (1184x1280 no Canva; aqui só miniatura em opcao4/canva/).
- Só a arte, sem moletom (dono: "não quero moletom, quero a arte"): junto MAHdvc4HU3s, sílabas MAHdvYRzWUc.

### Opção 4 — método que chegou "igual à referência" (dez/2026)
- Subir a referência do dono para o repositório (público) e anexar na ElevenLabs com `creative_attach_reference_file` (URL raw do GitHub).
- `creative_edit_image` com **gpt-image-2.5-sunburst** ligado à referência: "extrair só a estampa, plana, fundo preto,
  manter letra e desenhos IGUAIS, tirar textos em inglês e o coração, adicionar 2027 no mesmo traço, lilás #A77BDB".
- Resultado: `opcao4/eleven2/R01–R04` (palavra inteira) e `R05–R08` (sílabas TER/CEI/RÃO). ~250 créditos por imagem.
- Rodada 2 (dono: "tira o pontilhado, muda a fonte do 2027, mais cara de rabiscado"): edição da R01 e R07 → `opcao4/eleven3/S01–S08`
  (recheio de rabisco de giz/canetão, contorno duplo tremido, 2027 em bolha rabiscada). Nunca usar costura tracejada.
- Rodada 3 (dono escolheu S01 e S08; pediu 10 empilhadas com outra letra, mais feito à mão): `opcao4/eleven4/T01–T10`
  T01–02 caneta Posca · T03–04 bomb de grafite com escorrido · T05–06 caderno (contorno + hachura + sombra 3D) · T07–08 pincel seco · T09–10 giz de quadro.
- Rodada 4 (dono escolheu T05 = caderno): `opcao4/eleven5/` V01–V02 palavra inteira, V03–V04 inteira + frases em inglês
  (see you next year / OR NOT !!! / coração), U09–U10 empilhada + frases. Partir da S01 (layout) + T05 (letra).
  ⚠️ Usar 2 referências com a foto do moletom gerou 8 imagens estragadas (brilho roxo estourado): mandar "no glow, no haze".
- Rodada 5 (dono: "frases gringas com a outra fonte, a de caderno sem frases"): `opcao4/eleven6/` W01–W02 bolha rabiscada inteira + frases,
  W03–W04 empilhada + frases. Conjunto atual: `opcao4/conjunto-final.jpg` (V01, T05, W01, W03).
  Dono escolheu W02 e W03 SEM as frases: `W02-sem-frases.png` / `W03-sem-frases.png` (frases apagadas em código por componente, resto idêntico).
- **Arte final opção 4** (`opcao4/final/`): `TERCEIRAO-inteira` (W02 sem frases), `TERCEIRAO-empilhada` (W03 sem frases),
  `TERCEIRAO-frases` (W01) — transparente + fundo preto, 1 cor **#996BB3 exato** (mesmo roxo das outras artes), ampliado 3×.
- **Mockups opção 4** (`python3 opcao4_mockups.py` → `opcao4/mockups/`): foto de moletom preto LISO gerada no ElevenLabs
  (`bytedance-seedream-5-pro`, 3:4, 1536×2048, 818 créditos cada) + estampa aplicada em código (relevo, sombra, textura do tecido
  por cima da tinta). Fotos em `opcao4/mockups/fotos/` (estúdio cinza, rua à noite, pátio de escola).
- **Combinações da opção 4 (dono, 15/12)**: 1) frente W02 (inteira) + costas W03 (empilhada), sem frases · 2) frente W01 + costas W04, com frases ·
  3) frente V01 (caderno inteira) + costas T05 (caderno empilhada). **Inteira/extensa sempre na FRENTE, empilhada nas COSTAS.**
- **Mockups de combinação: MESMO fundo e MESMA modelo em todos** (dono reprovou fundos diferentes). `python3 opcao4_combos.py`:
  costas = `estudio-2.png`; frente = `frente-1-1536.png` (editada da estudio-2 no `gemini-3-pro-image`, 3:4, ~1830 créditos cada, tom do fundo igualado).
  Frente: centro 770, topo 830, ~470 px (dono: "frente menor"). Combo 1 = BRASÃO no peito (lado direito de quem olha): centro 975, topo 880, 210 px.
  Costas: centro 772, topo 935 (logo abaixo da ponta do capuz, dono: "mais pra cima"), 430–520 px.
- Artes novas em #996BB3: `TERCEIRAO-empilhada-frases` (W04), `CADERNO-inteira` (V01), `CADERNO-empilhada` (T05).
- **Opção 4 no brand book** (`brandbook_v4.py`, agora 48 págs): abertura "Feito à mão." + por combinação 1 pág. de arte (frente/costas)
  e 1 pág. de moletom (frente e costas em cartões separados: lado a lado colado mostrava a emenda). Fica antes da prancheta e do "Obrigado".
- **Closes "de perto"** (pedido do dono: "imagem de zoom aproximado do gráfico no moletom"): `opcao4_combos.py` também gera
  `combo-N-close-frente/costas.jpg` (recorte 3:4 em volta da tinta roxa, achada pela cor; brasão com recorte mínimo de 900 px).
  No brand book: página "De perto." depois de cada mockup. Brand book agora **51 págs** (opção 4 = págs. 40–49).
- **PDF separado da parte nova** ("nova opção desenvolvida desde 09/12"): `brandbook_v4.py` agora gera os 2 PDFs —
  `final/terceirao-2027-brandbook.pdf` (completo, 51 págs) e `final/terceirao-2027-nova-opcao-desde-09-12.pdf` (11 págs: capa "Nova opção." +
  as 9 páginas da opção 4 + "Obrigado", numeração própria). Páginas da opção 4 ficam na função `opcao4()`.
- **Estrelinhas → exclamação e movimento (dono, 16/12: "só uma e não 4")**: `python3 opcao4_detalhes.py` lê os originais em
  `opcao4/final/antes-estrelas/`, apaga as estrelinhas por componente e deixa só a de cima. No lugar entram elementos recortados das
  folhas `opcao4/eleven7/X1.png` (traço bolha) e `Y1.png` (traço caderno), geradas no ElevenLabs (gpt-image-2.5-sunburst com a arte
  como referência, 433 créditos cada): inteira = **!!** ao lado do 2027; empilhada = **!** alto ao lado do TER. Linhas de movimento e estouro REPROVADOS
  ("não tá legal esses 3 riscos nem o risco debaixo"): nessas posições só apaga a estrelinha. Exclamação inclinada pro outro lado (ROT +8).
  Depois `opcao4_combos.py` e `brandbook_v4.py`.
  Sempre mandar a imagem das artes pro dono ANTES de montar o PDF.
- **54 posições pra escolher (dono: "não dá pra ficar em cima da letra... faz tipo 50 versões, bota número")**: `python3 opcao4_posicoes.py`
  → `opcao4/posicoes/01–54.png` + `folha-<arte>.jpg` (9 por arte: 01–09 TERCEIRÃO inteira, 10–18 com frases, 19–27 empilhada,
  28–36 empilhada com frases, 37–45 CADERNO inteira, 46–54 CADERNO empilhada). 1 estrelinha + 1 exclamação (! ou !!),
  cada uma no ponto LIVRE mais perto do alvo, com folga de 38 px das letras (nunca encostar). Dono escolhe 1 de cada arte.
- **ESCOLHA FINAL (dono, 16/12)**: 07 (sem a estrelinha) · 17 · 20 · 36 · 43 · 53 (sem a estrelinha). Dict `ESCOLHA` em `opcao4_posicoes.py`
  grava essas versões direto em `opcao4/final/` (transparente + preto). ⚠️ NÃO rodar `opcao4_detalhes.py` depois: ele sobrescreve as finais.
  Ao apagar a estrelinha, apagar também os pedaços soltos dela (traço inteiro dentro da caixa da estrela + 60 px), senão sobra um arquinho.
- **Prancheta de votação com a opção 4 (16/12)**: `python3 final-escolhas/prancheta_votacao.py` → 6 combinações em 2 linhas
  (1 Groovy, 2 Bolha retrô, 3 Merch vintage; 4 Bolha rabiscada, 5 Bolha com frases, 6 Letra de caderno, com selo "Opção 4"),
  cada uma com costas, frente e moletom. Depois `brandbook_v4.py` (pág. 50).

- Votação/opção 4: tirado também o brilhinho da costas da combinação 2 (versão 36, `ESCOLHA[36]=True`). PDFs leves (`*-leve.pdf`, ~7,5 MB e 2 MB) pra baixar no app: o completo de 18 MB não baixava.
