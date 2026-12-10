# dot. — Agência de Marketing

Este repositório é a memória da **dot.** Leia este arquivo inteiro antes de criar qualquer design, post ou página.
Toda vez que o dono corrigir algo ("não é assim", "sempre faça X"), **atualize este arquivo** e faça commit.

## ⭐ MÉTODO OFICIAL DE POSTS (aprovado pelo dono: "muito top, guarda essa forma de fazer")

Post aprovado: `designs/2026-10-site-lento-v6.png` · Modelo para copiar: `designs/modelos/post-cena-ia.html`
Alvo de qualidade: `referencias/inspiracao/setup-aventura-exemplo-principal.jpg`

**Passo a passo**
1. **Conceito com humor**: personagem/cena que vira metáfora da mensagem (ex.: esqueleto de óculos pixelados que morreu
   esperando o site carregar, caneca "SÓ MAIS UM MINUTO...").
2. **Claude escreve o prompt** (em inglês) e **gera a imagem sozinho** com `python3 tools/gerar-imagem.py "prompt" saida.png`
   (precisa de `GEMINI_API_KEY` ou `OPENAI_API_KEY` no ambiente; sem chave, o dono gera na IA e manda).
   O gerador gratuito Pollinations foi testado e tem qualidade ruim + marca d'água: não usar.
   Prompt sempre com: personagem 3D cinematográfico hiper-detalhado, estilo Pixar + realismo, **neon azul vivo `#3D6EF5`**,
   rim light ciano, faíscas/partículas azuis, névoa volumétrica, profundidade de campo, cores saturadas,
   personagem nos 2/3 de baixo e **espaço escuro no topo para o título**, 4:5.
3. **Montagem (Claude)**:
   - Imagem em tela cheia 1080×1350 (`saturate(1.15) contrast(1.05)`); recorte do personagem com `rembg` numa camada **acima** do título.
   - **Título em 2 linhas, fonte League Gothic** (ultra-condensada), maiúsculas, bloco de ~720 px centralizado:
     linha 1 branca 178 px · linha 2 **206 px** com degradê **horizontal** `#DCE6FF → #8FB0FF → #4F80FF → #3D6EF5` e brilho azul desfocado atrás.
   - O personagem cobre **só a parte de baixo da linha 2**.
   - **Desfoque em algumas letras** (1ª e última de cada linha, `blur(2.5–4px)`). **Sem ranhuras/textura.**
   - Cabeçalho tipo perfil centralizado: ícone redondo "dot." + **Agência dot.** + selo azul de verificado, `@marketingdotagency` embaixo.
   - Coluna de ícones de ferramenta de design à esquerda do título; faíscas azuis **na frente** das letras.
   - **Frase de baixo obrigatória** (o dono reclamou quando sumiu): 1 linha Inter 30 px sobre degradê escuro,
     com números/palavras-chave em negrito (destaque em `#8FB0FF`), e a fonte do dado em caixa alta pequena embaixo.
   - Vinheta leve. Exportar com `node tools/post-to-png.js`.

**Não fazer (reprovado)**: fonte Anton no título desse estilo, ranhuras nas letras, objeto 3D isolado em fundo liso (v3/v4),
foto de banco recortada com filtro azul (v2), cards e mockups como visual principal.

## ⭐ CARROSSÉIS (método atual: fotos reais + gerador)

Carrosséis prontos (7 slides cada): `designs/carrossel-iceberg/` (Google Ads), `designs/carrossel-contagem/` (sites),
`designs/carrossel-estrelas/` (Perfil no Google/avaliações). Cada pasta tem `slides.json`, `assets/` e `visao-geral.jpg`.

**Receita**
1. **Formato famoso + metáfora visual única** para o carrossel inteiro (iceberg/mergulho, contagem regressiva/foguete,
   universo/estrelas). Cada slide = 1 ideia, com título em 2 linhas e frase de baixo com negrito azul.
2. **Imagens**: `python3 tools/buscar-imagens.py "termo em inglês" pasta 20 [bing|nasa|aberta]` → olhar `folha.jpg`.
   - `nasa` = melhor fonte (API aberta, fotos espetaculares em 1920px+: foguetes, astronautas, Terra, galáxias).
   - `bing` = ótimas fotos, mas embaralha resultados com buscas seguidas: conferir títulos em `fontes.txt`.
   - `aberta` (Openverse/Wikimedia) = fotos documentais; Google e DuckDuckGo bloqueiam (não usar).
3. **Cor da dot em todas**: `python3 tools/grade.py foto.jpg cena.png --foco X Y [--descer N] [--zoom Z] [--escuro E]`
   (recorte 4:5, sombras navy, luzes gelo, cor viva, bloom, vinheta). `--descer` abre espaço escuro no topo para o título.
4. **Recorte na frente do título** com rembg (`u2net` em imagem ≤ 900 px para não estourar memória). Só usar quando o
   objeto cobre no máximo a parte de baixo da 2ª linha: se cobrir palavras importantes, tirar o recorte ou descer a cena.
5. **Gerador**: `python3 tools/carrossel.py designs/<pasta>/slides.json [slide ...]` monta HTML + PNG de todos os slides:
   cabeçalho perfil, contador n/7, rótulo de nível, título League Gothic com ajuste automático de largura (máx. 880 px),
   desfoque em letras `{b1}X{/b}`, anotações HUD (ponto → etiqueta), medidor lateral (profundidade, T-3…, 1★…5★),
   partículas (`bolhas`/`faiscas`), frase + rodapé, `extra_html` (ex.: botão do WhatsApp no último slide).
6. Revisar a `visao-geral.jpg`: legibilidade do título, nada colado no cabeçalho, anotações fora do título e da frase.
7. Checklist de erros já cometidos (revisar slide a slide em tamanho grande):
   - recorte cobrindo letra do título (usar `desloc`/`desloc_recorte` no slides.json para descer cena/recorte, ou tirar o recorte);
   - frase de baixo quebrando com palavra órfã na 2ª linha (encurtar: cabe ~60 caracteres numa linha);
   - etiqueta HUD encostando no medidor lateral ou apontando para área vazia/escura;
   - cena estourada de branco ou escura demais; cor fora da paleta (ex.: bandeira vermelha → `--forca 0.8`);
   - rodapé repetindo o medidor: usar fonte do dado e/ou "ARRASTE →".

## ⭐ VÍDEO REELS EM COLAGEM POP-ART RETRÔ (aprovado pelo dono: "tá top, salva como fazer")

Receita completa, código Remotion, imagens e ferramentas: **`videos/devoradora-pop/COMO-FAZER.md`**.
Resumo do que o dono cobrou:
- Recriar referência = **praticamente igual**: comparar lado a lado nos mesmos segundos e copiar cada cena (posição, tamanho, cor, movimento).
- "Cores da dot" num vídeo vibrante = manter a paleta da referência e trocar **só o vermelho dos fundos** pelo azul da dot
  (não pintar tudo de azul: ficou monótono e foi reprovado).
- **Textura em tudo, fundos inclusive**: papel, grão animado, poeira, vinheta. Recortes posterizados com retícula (cara de impresso).
- Fotos **retrô** (anos 50/60), não foto de banco moderna. Claude busca sozinho (pngwing) e recorta com rembg.

## ⭐ VÍDEO REELS EM TIPOGRAFIA CINÉTICA (aprovado pelo dono: "tá top")

Vídeo, receita, código e imagens: **`videos/sistema/COMO-FAZER.md`** ("O sistema por trás do crescimento").
Cenas claras (degradê branco → gelo → azul) alternando com pretas de brilho azul, Inter Tight com palavras entrando
com borrão de movimento, texto digitado com cursor, câmera atravessando o texto, ícones 3D desfocados,
pílulas de vidro com os serviços, e os **posts e o site reais da dot** como prova de trabalho. Fecho com o manifesto.

## Capa com animal "brabo" (aprovado como direção, estilo do camaleão da Setup)
`designs/carrossel-dot/01-capa.png`: foto real de lobo (Bing) recortada com rembg, tom frio + luz azul de recorte,
óculos pixelados "deal with it" desenhados em PIL, fundo = cidade à noite desfocada + névoa e brasas azuis.
Título atrás do animal: as pontas das orelhas cobrem só a base da 2ª linha (`desloc_recorte` ajusta).
Texto com atitude ligado ao animal ("A DOT CAÇA / CLIENTE PRA VOCÊ.").

## ⭐ VÍDEOS EM GAME PIXEL-ART PRA EVENTO (aprovado pelo dono: "SHOOOOW, guarda tudo isso")
Tudo em **`plagio/evento-teto-block/jogo/COMO-FAZER.md`** (motor `engine.js`, render Playwright, trilhas em numpy, músicas em `musicas/`).
- **Aprovados**: `video/v3-ritmo.mp4` (jogo de ritmo do Teto: rank BLOCADO, 28 s, final parado 7 s) e
  **`video/v4-corrida-szigo.mp4`** (jogo de corrida pro DJ Szigo, o mais elogiado: carro rebaixado com paredão no porta-malas,
  Coppetti de copiloto, rivais = line-up, NITRO na volta do grave, chegada no endereço, tela final com line-up completo).
- Regras que o dono cobrou: pixel art nas cores do flyer; 9:16, **~28 s com tela final parada ~7 s** (infos legíveis, nada cobrindo data/endereço);
  começo sem pressa; **música do próprio artista** (o dono manda gravação de tela; detectar BPM/tempo forte com librosa e sincronizar notas/cortes
  na batida, o grave/drop cai junto com a ação principal); efeitos sonoros por cima sem desafinar (percussivos);
  versão de um DJ do line-up = **ênfase nele, os outros (inclusive o headliner) iguais**; estética do gênero dele (funk → carro/paredão);
  quando o dono diz "não curti / faz uma muito melhor, diferente", trocar o **conceito de jogo**, não só reskin.
- Reprovado: `v3-szigo` (reskin do jogo de ritmo com paredão).

## Jogo ATO Creative (pool party)
**Vôlei na piscina em PIXEL ART** (canvas 216 px de largura ampliado sem suavizar, tudo procedural, sem assets): `ato-creative/jogo/index.html`,
publicado em https://claude.ai/artifact/NqMc1sLEXvVk6uCrX8S3u8 (republicar no mesmo link). Quando o dono manda um prompt de cena, é a **aparência do jogo**, não pra gerar imagem.
- **Controle = tocar/arrastar pros lados** (setas/A-D no PC) pra ficar embaixo da bola; a batida é automática. Ponta do braço manda na diagonal, bem no meio = CORTADA. 7 pontos.
  Reprovados: clicar na hora certa (timing) e o visual 3D three.js ("esse visual tá mt ruim", "tem que ser de pixel").
- Visão de trás do seu jogador (boné vermelho), quadra em perspectiva, 2 rivais do outro lado da rede "ATO CREATIVE".
- Cenário = **pousada de madeira na Praia do Rosa** (chalés de telhado vermelho nos morros, mar azul petróleo com barbatana de tubarão, sol vermelho
  em retícula, deck, bar de palha, varal de lâmpadas, palmeiras, DJ com caixas pulsando e galera dançando na batida). A mansão branca foi reprovada.
- **Bola em pixel art** azul/branco/amarelo com contorno preto (referência do dono).
- **Identidade da ATO** (PDF em `ato-creative/identidade/`): festa de rap/trap com cara de cartaz de rua (xerox, retícula, contorno preto, papel rasgado).
  Cores: vermelho `#E0283C` (sombra `#C8102E`), preto `#0D0D0D`, cinza-papel `#D9D6CF`, osso `#F2EFE8`, azul petróleo `#2C5C8A` (edição Tour de Verão).
  Logo = "ATO" preto condensado num círculo vermelho com contorno grosso (selo). Mascote = palhaço saindo da caixa. Títulos Anton; textos Press Start 2P.
  Edições = mundos (Tour de Verão = praia/tubarão/azul petróleo, com Praia do Rosa no line-up). Logo e mascote são da ATO: usar com autorização.
- **Música = "Salseiro" (Dj Alexia, Mc DDSV, Dj Salim, DJ SZIGO)**, mandada pelo dono (gravação de tela do Spotify), 130 BPM, fase da batida .244 s.
  Fica embutida no HTML em base64 (`window.ATO_TRILHA`, mp3 96 kbps, cópia em `ato-creative/jogo/musica/salseiro-trilha.mp3`) e toca no Web Audio (`TR`, `trilhaToca`):
  intro calma 0–4,40 s (batida 9 = grave entra = `TR.D`), depois loop de 8 compassos do grave até a volta (`TR.L1` = batida 41). `batida()` segue a música, então bobo, galera, DJ e borda do DROP pulam no tempo dela.
  Reage ao jogo: volume sobe no rally/DROP e no DROP entra um grave extra em cada batida. O chiptune antigo só toca se a música não decodificar. Pra trocar a música: mesma receita (librosa pra BPM/fase/drop, loop de compassos inteiros).
- **Abertura de fliperama** (pedido "faz a 9 afuuu"): o jogo abre com **cortinas vermelhas de teatro fechadas** (`cortinas(e, sobe)`: veludo com dobras, sanefa com franja dourada e selo ATO,
  **logo ATO bordado em fio dourado** no alto da cortina (pedido do dono, máscara 96 px tirada de `identidade/logo-ato-oficial.png`: ponto cheio, cordão e corrente em volta, letras vazadas mostrando o veludo; fica dividido na emenda e abre junto com a cortina), "TOCA PRA / ENTRAR NA FESTA" em dourado, bobo espiando pela fresta (mais embaixo, depois do LIGA O SOM), embaixo "UMA PRODUÇÃO @ATOCREATIVE" (pedido do dono, no lugar de PRAIA DO ROSA); 3 **refletores** grandes no chão do palco jogando círculos de luz grandes que varrem a cortina, com facho (dentro da luz a dobra e a emenda do meio somem: "divisão no meio estranha", "muito pequenos") (some quando a cortina abre); a porta antiga com fios no escuro foi reprovada: "esse começo n ta legal"). O toque libera o som e as cortinas **abrem** (som de cortina),
  presas nas laterais com cordão dourado; quando o bobo puxa os fios, as cortinas sobem e o título desce.
  Depois, sincronizado com a intro da música: holofote acende piscando → o bobo marionete desce pelos fios e quica → "HA! HA! HA!" → ele puxa os fios e "TOUR DE" / "VERÃO" descem pendurados →
  tela treme com vermelho piscando nas 2 últimas batidas → **no grave**: flash branco, tremida, confete, capa inteira aparece e o bobo voa pro canto dele. Toque pula (a música vai direto pro grave).
- `window.__ato.simula('esperto'|'casual', n)` testa o equilíbrio sem tela.
- **Capa inicial aprovada = "RAIOS"** (escolhida entre 10, prancha em `ato-creative/jogo/capas-10.jpg`): raios vermelhos girando com retícula, **título "ATO TOUR DE VERÃO"** (selo ATO grande + TOUR / DE / VERÃO em Anton; o dono pediu, antes era POOL PARTY) em Anton
  osso com extrusão preta, faixa preta "POOL PARTY · PRAIA DO ROSA", **bobo da corte MARIONETE** em pixel (referência do dono: chapéu de 3 pontas roxo/vermelho com guizos, cara branca de sorriso malandro, gola e saia de pontas, losangos de arlequim, luvas brancas, membros de madeira articulados, sapatos de bico; `marionete()`, sprites em 1,5x por `spriteCabeca/spriteTronco`) pendurado por fios dourados numa cruzeta, dançando na batida (braços e joelhos sobem alternados) sobre um disco azul-marinho com holofote, instruções curtas e botão JOGAR.
  Reprovados na capa: bobo mural antigo ("joker feio") e o logo oficial ATO em pixel no lugar dele ("não curti nem um pouco"; arquivo do logo fica em `ato-creative/identidade/logo-ato-oficial.png`).
  **Topo da capa** (pedido do dono): no horizonte embaixo do título, no lugar do mar, **multidão pulando com DJ** (boné vermelho, fone, braço pra cima na batida), cabine com "ATO", caixas de som pulsando, luzes varrendo o céu e confete; o **mar fica embaixo** (onde antes estava a galera) com barbatana de tubarão e boias. **Título da capa em pixel** (desenhado fora da camada HD com `HDoff`).
  O cartão de papel antigo foi reprovado ("feio, quero mais pika").
  **Capa v2** (pedido "melhora a capa"): raios saem do selo ATO (o selo é o sol, com ondas de som), TOUR DE / VERÃO entrando com animação e tremida,
  palmeiras em silhueta, mar azul petróleo com barbatana de tubarão passando, "5 JOGOS" com os ícones dos jogos, galera em silhueta pulando na batida embaixo.
  No PC o fundo da página é o mesmo cartaz (raios vermelhos com retícula) em volta do jogo.
- **Telas de fim**: cartão com fita e selo ATO, rank como carimbo vermelho torto, estrelas de meta (1 a 3 por jogo, mostradas também no menu) e
  botões **DE NOVO** (joga o mesmo jogo de novo) e **MENU**. Vibração no celular em ponto perdido, cortada e vitória.
  **Legibilidade (o dono reclamou: "ilegível, o menu e de novo não dá pra ler")**: texto pequeno sempre em **Press Start 2P 8 px** (com sombra preta);
  Anton abaixo de ~18 px no canvas de 216 px vira borrão (letras fecham). Carimbos não giram com reamostragem (quebrava as letras): degrau de 1 px a cada 2 letras.
  Press Start 2P não tem ★; acentos maiúsculos (Ã Ó Ê Ç...) a fonte achata, então `rot()` desenha a letra base + acento em pixel (`ACFP`), e `poe()` sobe o acento sem mexer na linha da letra.
  **Menu** ("ruim de ler cada minigame" e depois "posição dos textos ta ruim"): nome do jogo em Anton 18 alinhado pela linha de base (`ref.ay - tn.ay`: acento não empurra o nome pra baixo),
  subtítulo curto (máx. ~16 letras, não encostar no ícone) e estrelas + recorde em Press Start 2P 8; cartões de 53 px a cada 60 px, nada encostando na borda rasgada.
  **Ampliação nítida** (`nitido()`): em escala quebrada (ex.: 1,8x no painel do PC) amplia primeiro em inteiro e depois suaviza, pra todo pixel ter o mesmo tamanho.
  **Textos em HD (o dono ainda achava ilegível depois disso)**: todo texto de `rot()` desenhado com `poe()`/`poeR()` no `g` vai pra uma **camada HD** (`tbuf`, resolução real da tela, `TS` = 2 a 5x)
  por cima da arte em pixel; a arte continua pixel. `achata()` joga os textos já desenhados pra camada de pixel quando algo cobre a tela (preenchimento de tela cheia em `R()`, fundo xadrez `escurece()`), pra manter a ordem das camadas.
  Texto novo: sempre `poe(rot(...))` ou `poeR(cv, x, y, w, h)` (escalado); nunca `g.drawImage` direto de um `rot`. Carimbo = moldura em pixel + texto HD girado. O card de story usa a mesma camada em 5x (texto nítido no PNG).
- **Card de story** (botão azul "POSTA NO STORY" nas telas de fim, ou tecla S): gera PNG 1080×1920 em pixel art (raios vermelhos, selo ATO, "ATO TOUR DE VERÃO",
  cartão de papel com jogo, placar/pontos, estrelas e carimbo, "BATE ESSA SE FOR CAPAZ!", "MARCA A @ATOCREATIVE", galera em silhueta). Prévia com
  COMPARTILHAR (share do celular), SALVAR IMAGEM (capacidade `downloads` do artifact) e FECHAR.
- **Enfeites reais das festas** em pixel: boneco inflável de arlequim no canto direito; recortes de madeira (palhaço triste e mão com cartas A-T-O-♥) dos lados do DJ.
- **Botão MENU** (aba vermelha no canto de cima, ou Esc) em todos os jogos volta pro menu. **Pausa automática** quando sai do app/aba (notificação, troca de app) ou tecla P: tela "PAUSADO" e um toque volta.
  Nos primeiros segundos de cada jogo, a dica de baixo vem com uma **mãozinha em pixel** mostrando o gesto de arrastar.
- **Mais foda** (pedido "quero deixar mais foda ainda"): impacto em tudo (tremida de tela, hit-stop, zoom rápido, flash) via `impacto()`/`FX`;
  bola pega fogo na cortada e no ON FIRE (3 pontos seguidos); "MATCH POINT!"; câmera lenta no ponto final;
  **tela VS estilo jogo de luta** antes do vôlei (VOCÊ em vermelho × ATO CREATIVE em azul petróleo, "VS" caindo com tremida, toque pula);
  **TOP 5 de fliperama** por jogo (3 iniciais num tecladinho em pixel, salvo no aparelho: serve pra tablet/totem na festa).
  **Música reage ao jogo** (`hype()`): rally longo/meta 2 = mais grave e chimbal; ON FIRE, match point, tubo ou meta 3 = DROP (bumbo em todo tempo, caixa, melodia uma oitava acima) com a borda da tela pulsando vermelha no grave.
  Ranking compartilhado entre aparelhos NÃO dá no link do Claude (só dono/colaboradores gravam): por isso existe a versão Vercel abaixo.
- **Versão site/app na Vercel** (pedido: ranking online + virar app; no ar em https://ato-tour-de-verao.vercel.app, projeto `ato-tour-de-verao` na conta Vercel do dono, deploy pelo CLI `vercel deploy --prod` a partir de uma cópia de `ato-creative/app/`): pasta **`ato-creative/app/`**, passo a passo em `ato-creative/app/LEIA-VERCEL.md`.
  `build.py` gera `index.html` + `sw.js` a partir de `jogo/index.html` (**rodar depois de toda mudança no jogo e commitar**). Liga `window.ATO_ONLINE`:
  TOP 5 GERAL (faixa azul) vindo de `api/ranking.js` (Upstash Redis, TOP 10 por jogo, validação + limite por IP), botão **BAIXA APP** na capa
  (Android = aviso de instalar; iPhone = instrução), tela cheia no 1º toque no celular, offline pelo service worker, ícones = selo ATO em pixel (`__ato.icone`).
  **Telão** `/telao` (`telao.html`): cartaz de raios vermelhos com os 4 TOP 10, QR code pro jogo, letreiro "MARCA A @ATOCREATIVE", atualiza a cada 8 s,
  pisca quem entrou e carimba "NOVO REI!"; `?demo` mostra dados de mentira. Testado localmente com Redis falso (`vlocal.js` no scratchpad).
- **Tela VS** sem nomes (pedido: "não precisa ter nomes, só versus"): saíram VOCÊ, ATO CREATIVE e JU E DUDA; fica o seu boneco × as 2 rivais e o VS gigante.
- **ALTINHA é com pé, joelho, ombro e cabeça (nunca mão)**: cada toque sorteia a parte (`PARTE`), a bola chega na altura dela e o boneco faz a pose (`spriteMini` frames 3 pé, 4 joelho, 5 ombro, 6 cabeça);
  as amigas também. Falas (as antigas foram reprovadas: "as falas dele estão ruins"): DE PÉ! / DE JOELHO! / DE OMBRO! / DE CABEÇA!, no toque perfeito DE LETRA! / JOELHINHO! / OMBRINHO! / CABECINHA!,
  a galera comenta em dourado (É O BAILE! / SENTA AQUI! / NEM VIU, NÉ? / TÁ, TE ENTENDI!) e quem passa fala TOMA, PAI! / É TUA! / SEGURA ESSA!. Só 1 fala na tela por vez.
  **Mais natural** ("a bola só ia reta"): bola faz curva, as amigas andam pra receber e se mexem paradas, trocam passe entre elas e fazem embaixadinha (até 2 toques antes de voltar pra você).
  **Tubarão no mar** escrevendo "ATO CREATIVE" com sangue (`tubaraoSangue`): barbatana passa letra por letra deixando rastro vermelho em degrau, fica uns segundos e some; repete a cada 17 s.
- Falas das rivais quando ELAS fazem ponto (pedido do dono, com mais chance de sair): **"VAI TU TI FUDE!", "TÁ, TE ENTENDI!", "TOMA, PAI!"**.
- **Rivais com personalidade** (pedido: "girias gauchas"): **JU** (morena, biquíni azul) e **DUDA** (loira, biquíni vermelho), balão de fala com o nome
  (`FALA_RIV`: provocação no saque, comemoração, raiva, cortada, ON FIRE, match point, fim) usando **só as gírias escolhidas pelo dono** (de listas numeradas): VAI TU TI FUDE! · TÁ, TE ENTENDI! · TOMA, PAI! · É O BAILE! · NEM VIU, NÉ? · CHORA NÃO! · SENTA AQUI! ·
  FOI CAGADA! · QUE CHINELAGEM! · DEU, NÉ?. Reprovadas: gaúcho forçado (BAH, TCHÊ, TRILEGAL, BAGUAL, GURI...) e as genéricas de rap (BRABO!, NO GRAVE!, É NÓIS!, CHAVE!...).
  Gíria nova só com o dono escolhendo; pulam de alegria no ponto delas e bufam (rabisco vermelho) no seu. Suas falas: É O BAILE!, SENTA AQUI!, NEM VIU, NÉ?, TOMA, PAI!
- **Comemoração do fim do vôlei**: ganhou = "CAMPEÃO!" + "O ROSA É TEU!", fogos do DJ, galera pulando de bomba na piscina, rivais afundando de vergonha, música no DROP;
  perdeu = rivais pulando felizes e jogando água em você ("TCHIBUM!"). Toque pula depois de 1,6 s.
- **Bônus**: ICE NUG (cara na beira da piscina oferece "UM TRAGO?"; ir até o canto dele = MUITA fumaça (baforadas grandes e anéis), tela tremendo e quadra encolhe 15 s com boias) e
  (durante o ICE NUG, bola deles que cai FORA das boias = **ponto seu**, "FORA DAS BOIAS"; o dono achou injusto quando era ponto deles)
  JÄGER (garrafa cai na piscina do nada; pegar = tela inteira verde/laranja Jägermeister 12 s, toda batida vira cortada "JÄGERBOMB!"). Marca Jäger precisa de aprovação do patrocinador.
- Equilíbrio: o dono achou difícil pontuar → quadra deles maior (KZ .34) e rivais um pouco mais lentos; alvo = bot casual ganhando ~50% com placar apertado.
  Teste de dificuldade com jogador "humano" simulado (atraso + erro de mira, `hum.js`): ALTINHA era injusta (jogador médio morria em 7 s) → passes começam mais perto e mais lentos,
  área de alcance maior no começo (13,5 → 10) e 1 segunda chance por partida ("UFA! SALVARAM!"). Estrelas: altinha 8/25/60, trilha 200/520/820 (chegar com 7+ coisas = 3 estrelas).
- **Minigames** (botão JOGAR da capa abre o menu "ESCOLHE O ROLÊ", cada um com recorde salvo): ALTINHA COM A GALERA, AREIA QUENTE (pisar em canga/sombra
  até o mar, medidor de pé queimando), DESCE A TRILHA (isopor com latinhas, fica na trilha, desvia de pedra/raiz/galera), SURF NO ROSA (2D de lado: arrasta o surfista na parede da onda, foge da espuma, tubo vale x3, desvia de surfista/boia/bodyboard, pega selos ATO).
  Surf e areia quente ficam em **2D** (pedido do dono). **Manobras no surf** (pedido "quero q ele faça manobras"): descer e subir rápido até a crista = **aéreo**
  (AÉREO 360! / BACKFLIP! / ALLEY-OOP!, revezando; o surfista cresce no ar com rastro, sombra na água, câmera lenta no alto, música no DROP), subida curta = BATIDA!, ir pra direita e virar rápido pra esquerda = CUTBACK!;
  manobras seguidas em 2,4 s fazem **COMBO** até x3. Metas do surf subiram pra 300/1000/2500. **Surf**: céu claro, morros verdes do Rosa, face da onda em degradê turquesa com linhas, **tubo = lábio jogando por cima com cortina translúcida caindo (listras d'água) e sombra embaixo do lábio**; a elipse azul-escura de "buraco" foi reprovada ("tubo mt feio"). **Trilha**: o personagem leva uma pilha de tralha de praia na cabeça que balança (curva rápida derruba); visual copiado das fotos de trilha do Rosa do dono: capim aberto, gravatás, pedras de granito, cerca de mourão cinza com arame, placa de madeira com letras vermelhas ("PRAIA VERMELHA"), mar e costão do lado. **Altinha e DESCE A TRILHA em isométrico** (a trilha 2D de cima foi reprovada: "tá mt ruim"):
  trilha desce o morro em zigue-zague com degraus de madeira, mata atlântica, pedras com adesivo ATO, lambe-lambes, bandeirolas, caixa do palhaço (mascote),
  vira-lata caramelo atravessando, galera subindo, latinhas; no fim o arco "PRAIA DO ROSA · ATO TOUR DE VERÃO" e o mar.
  Areia quente turbinada: textura, conchas, pegadas, restinga com cerquinha, guarda-sóis com selo ATO, cooler/bandeira ATO, garotas tomando sol, mateiro ("OLHA O MATE!"), água de coco, bordas da tela esquentando.
- **Mais ATO em tudo** (pedido do dono): menu com ícone de cada jogo em selo redondo; avião puxando faixa "ATO POOL PARTY" no céu do vôlei e do surf; lambe-lambes e bandeirolas no bar da altinha.
- **Cara da Praia do Rosa** (fotos do dono): céu azul claro, morros verdes arredondados com casinhas, costão escuro na ponta, areia larga bege, várias linhas de onda branca.
- **Garotas em tudo** (pedido do dono): galera ~60% garotas de biquíni (`o.mina` no `spriteMini`), as 2 rivais do vôlei são garotas, amigas da altinha, surfista rival e galera na areia do surf.
  Têm que ser de praia e verão (ideias genéricas foram recusadas). **ALTINHA em isométrico "3D"** no estilo pixel art aconchegante da referência do dono
  (mar turquesa com espuma, costão, barco, quiosque de madeira, chalés de telhado vermelho, cangas, guarda-sol, coqueiros); arrasta pra qualquer ponto da areia.

## Jogo Block Office (Block Hunt)
Agora é um **arcade quebra-tijolo da collab BLOCK OFFICE × HARD JEANS SANTO**: ideia em `block-office/ARCADE-IDEIA.md` (o Block Hunt 3D foi substituído; histórico em `block-office/COMO-FAZER.md`).

## Radar de vagas gringas (para o Antônio)
Tudo em `vagas/COMO-FAZER.md`: painel https://claude.ai/artifact/A7oWm5gPpGMQZcaEEU8Sjq, agente 2x/dia (`vagas/AGENTE.md`), botão APLICAR monta portfólio sob medida.

## Kit de carreira (AI Job Search)
`carreira/` = cópia do kit MIT ai-job-search com o perfil do Antônio preenchido. Ler `carreira/LEIA-ANTES.md`.

## Projeto paralelo: @plagio.zip
Tudo em `plagio/COMO-FAZER.md` (moldura, P&B com cor de destaque, Drive em PLAGIO POSTS / Semana N / Post NN.jpg + Post NN - legenda, upload automático via Apps Script).

## A agência

- Nome: **dot.** (sempre minúsculo, com o ponto azul no final)
- Instagram: **@marketingdotagency**
- O que vende: **Sites e Google Ads** para empresas que querem ser **encontradas**.
- Conceito da marca: "dot" = ponto. Frase-chave: **"Todo grande resultado começa em um ponto."**
  Use esse trocadilho do ponto (bolinha azul, ponto final em destaque) sempre que fizer sentido.

## Site oficial

- Publicado em: https://claude.ai/artifact/LrAMsj9fehJMrUnzLa7bzm. A cópia do código está em `site/index.html`.
  Para editar o site, atualize o artifact nesse mesmo link (não crie outro).
- Título: **"dot. Marketing de Alta Conversão"**. Subtítulo: "Sites + Google Ads que transformam busca em cliente".
- Seções: 001 A dot (manifesto "Feito pra quem quer vender.") · 002 Serviços · 003 Método · 004 Resultado · 005 Contato.
- **Serviços**: 01 Sites · 02 Landing pages · 03 Google Ads · 04 Perfil no Google (Perfil da Empresa / Maps).
- **Método dot**: 01 Diagnóstico → 02 Execução → 03 Otimização (relatório todo mês).
- Manifesto: "A gente não faz um pouco de tudo. A gente faz o que traz cliente."
- **Dados que a dot usa** (sempre com a fonte):
  - 53% desistem se o site demora mais de 3 s no celular (Google)
  - 0,05 s para formar a primeira impressão de um site (Lindgaard et al., 2006)
  - 27,6% dos cliques vão para o 1º resultado orgânico (Backlinko)
  - US$ 8 de lucro médio para cada US$ 1 em Google Ads (Google Economic Impact, EUA)
  - +300% de contatos com site novo + Google Ads (resultado de cliente)
- **WhatsApp / contato**: (51) 98906-1441
- Identidade no site: fundo `#05060D`, azul `#2B6BFF`, azul claro `#8FB0FF`, gelo `#DCE6FF`, cinza `#A4AAC0`.
  Fontes: **Inter Tight 900** (títulos gigantes em maiúsculas, bem apertados), **Sriracha** (uma palavra "pincelada" por título, inclinada -3°),
  **JetBrains Mono** (rótulos numerados tipo `001`, botões). Esfera azul 3D, bordas em gradiente azul, botão flutuante do WhatsApp.

## Nível de qualidade desejado (padrão "foda") — LEIA ANTES DE CRIAR

**POST DE EXEMPLO PRINCIPAL: `referencias/inspiracao/setup-aventura-exemplo-principal.jpg`** (o dono escolheu este como o alvo).
- A imagem é uma **cena ilustrada inteira (full-bleed)**, gerada por IA: personagem 3D estilo cinema/Pixar hiper-detalhado,
  com **humor e atitude** (camaleão de capacete, óculos pixelados "deal with it", chiclete), num cenário com fumaça,
  faíscas, lava, poeira e profundidade de campo.
- O título fica **dentro da cena**: 2 linhas, condensado, com **textura suja/gasta**, a 2ª linha em degradê da cor da marca,
  e o personagem **na frente** de parte das letras.
- Cabeçalho pequeno com logo + nome + @ verificado. Detalhes de "interface de design" (ícones de ferramentas) na lateral.
- Para a dot: mesma pegada, mas com **luz e atmosfera azuis** (neon azul, partículas azuis, fundo escuro).
- Claude NÃO consegue gerar essa cena com código/3D de objeto. Fluxo: Claude escreve o prompt → o dono gera na IA de imagem
  → Claude recorta o personagem, monta título com textura e camadas e exporta.
- **Versão mais próxima do alvo: `designs/2026-10-site-lento-v6.png`** (v5 reprovada pela fonte e pelas ranhuras).
  Ajustes da v6 (copiar sempre):
  - Fonte do título **League Gothic** (ultra-condensada e alta), NÃO Anton. Linha 1: 178 px branca. Linha 2: 206 px, um pouco maior.
  - Linha 2 com degradê **horizontal** `#DCE6FF → #8FB0FF → #4F80FF → #3D6EF5` (no exemplo, amarelo → laranja).
  - **Desfoque em algumas letras** (profundidade de campo): 1ª letra de cada linha e última letra, `blur(2.5–4px)`.
  - **Sem ranhuras/textura** nas letras.
  - Bloco do título com ~720 px de largura, as duas linhas com larguras parecidas; o personagem cobre só a parte de baixo da linha 2.
  - Cabeçalho tipo perfil: ícone redondo "dot." + **Agência dot.** + selo azul de verificado, `@marketingdotagency` embaixo.
  - Ícones de ferramenta de design em coluna à esquerda do título; faíscas azuis na frente das letras.
  - Frase de baixo com o dado + fonte (obrigatória).
- Primeira tentativa nesse fluxo: `designs/2026-10-site-lento-v5.png` (esqueleto de óculos pixelado esperando o site carregar).
  Receita da montagem:
  - Cena da IA em tela cheia (1080×1350); recorte do personagem com `rembg` numa camada acima do título.
  - Título em 2 linhas Anton (150 px branco + 168 px degradê `#BFD1FF→#5F8FFE→#2F5BEA`) com brilho azul desfocado atrás,
    posicionado para a cabeça do personagem cobrir a parte de baixo da 2ª linha.
  - Textura gasta no título: filtro SVG `feTurbulence baseFrequency="0.035 0.09" numOctaves=5` +
    `feColorMatrix` alpha = `-10*R + 7.6` (arranhões horizontais discretos, nada de granulado).
  - Cabeçalho `dot. │ @MARKETINGDOTAGENCY`, toolbar de designer na lateral esquerda, dado + fonte em 1 linha embaixo.
  - Texto com humor: "ELE SÓ QUERIA / VER SEU SITE." (o personagem e a piada vendem a mensagem; o dado vem pequeno).


O dono quer posts **mais modernos e profissionais**, com **imagens 3D/fotorrealistas, iluminação cinematográfica e qualidade insana**.
Inspirações (de outras agências, só como referência de nível, **nunca copiar**): `referencias/inspiracao/`.

O que faz esses posts parecerem profissionais:
1. **Uma imagem-herói forte é o post.** Um objeto ou personagem fotorrealista/3D que é uma **metáfora visual** da mensagem
   (bomba feita de dinheiro = lead que vai explodir; dardo no alvo = direção certa; marionetista = manipulação).
   Cards, mockups e gráficos viram secundários ou saem.
2. **Iluminação cinematográfica**: fundo escuro (low-key), luz de recorte (rim light) no objeto, holofote vindo de cima,
   brilho/névoa volumétrica, partículas, profundidade de campo. Na dot, **toda a luz é azul** (`#3D6EF5` / `#87A9FF`).
3. **Camadas texto × imagem**: o título gigante fica **atrás** do objeto/pessoa (a cabeça ou o objeto cobre parte das letras)
   ou o objeto sai por cima do título. Isso dá profundidade 3D.
4. **Tipografia enorme e ultra-condensada** ocupando a largura toda, em branco com gradiente leve para cinza/azul.
   Uma palavra de destaque na cor da marca. Às vezes letras vazadas (contorno).
5. **Pouquíssimo texto** na capa: frase curta acima + título gigante + no máximo 1 linha pequena ou etiqueta inclinada.
6. **Acabamento**: textura/grão sutil, vinheta, gradiente de cor nas bordas, detalhes de "interface de design"
   (caixa de seleção com cantos), contador de carrossel.

### Fluxo de produção (o que funciona)
- **Objetos 3D fotorrealistas**: modelos gratuitos da **Poly Haven** renderizados com three.js num estúdio escuro
  com softboxes azuis (reflexos azuis no metal). Ferramentas e passo a passo em `tools/render3d/`.
  Modelos úteis: pocket_watch, alarm_clock_01, dartboard, magnifying_glass_01, Megaphone_01, vintage_telephone_wall_clock,
  security_camera_01, digital_wrist_watch, desk_lamp_arm_01.
- **Fotos**: o projeto é fictício (não será postado), então imagens podem vir de qualquer lugar da internet.
- O título gigante fica **atrás** do objeto (z-index) e o objeto sobrepõe parte das letras.
- Acabamento obrigatório: brilho azul atrás do objeto, partículas de luz, degradê escuro na base para o texto, grão e vinheta.
- ❌ Não usar foto de banco com fundo recortado e filtro azul chapado (ficou "muito feio", v2 reprovada).
- ✅ `designs/2026-10-site-lento-v3.png` ficou "mais perto".
- ❌ `v4` (chão espelhado, relógio em pé, luz branca na frente, sem frase de apoio) foi reprovada: "muito pior que a anterior".

## Estilo visual dos posts (obrigatório)

Referências em `referencias/` (10 posts). **Olhe as imagens antes de criar qualquer post.**
Todo post tem que parecer da mesma família: se colocar lado a lado com as referências, ninguém pode notar diferença.

### Formato e grid
- **1080 × 1350 px (4:5)**, retrato. Margem lateral de ~90 px (cards podem ir até ~130 px da borda).
- Tudo respira: muito espaço escuro entre os blocos. Nunca encher a tela.
- Ritmo vertical do layout central (o mais usado):
  | Faixa (y) | Conteúdo |
  |---|---|
  | ~85 px | Cabeçalho `dot. │ @MARKETINGDOTAGENCY`, centralizado |
  | 130–210 | Frase de abertura em serifada itálica |
  | 210–460 | **PALAVRA-HERÓI** gigante |
  | 500–980 | Visual central (card, gráfico, objeto 3D) |
  | 1000–1260 | Fechamento: frase pequena ou rótulo + título de 2 linhas + texto de apoio |
  | ~1250 | Nota de rodapé pequena (fonte / "Valores ilustrativos.") |

### Dois layouts
1. **Central (padrão, 7 de 10 posts)**: tudo centralizado; cabeçalho `dot. │ @MARKETINGDOTAGENCY` no topo
   (logo branco, barra vertical fina cinza, @ em cinza claro).
   Refs: 01, 03, 06, 07, 08, 09, 10.
2. **À esquerda (apresentação, listas e mockups)**: logo `dot.` grande no canto superior esquerdo, @ ou tema
   ("GOOGLE ADS") no canto superior direito, títulos alinhados à esquerda. Refs: 02, 04, 05.

### Cores
| Uso | Cor |
|---|---|
| Fundo | `#05060A` quase preto azulado, com **brilho radial azul-marinho** (`#0B1A4A` → `#12275E`) atrás do visual central |
| Gradiente da palavra-herói (cima → baixo) | `#E4ECFF` → `#B6CBFF` → `#5F8FFE` |
| Gradiente do título azul de fechamento | `#87A9FF` (topo) → `#3D6EF5` → `#2F5BEA` (base) |
| Azul da marca / bordas ativas / glow | `#3D6EF5` (faixa `#2F5BEA`–`#5082FB`) |
| Serifada itálica e rótulos espaçados | azul claro `#9DB5FF` (rótulos às vezes `#7B97D6`) |
| Fundo de card | gradiente `#0E142A` → `#0B1023` |
| Texto principal | `#FFFFFF` · secundário `#B8BFCC` · nota de rodapé `#7A8194` |
| Negativo / "erro" (queda, risco, tachado) | vermelho-coral `#FA5F6D`, com glow; rótulo `#FF8D96` |
| Estrelas de avaliação | dourado `#FFCA50` (vazias em cinza-azulado) |
| Palavra "errada" (ex.: MITO) | cinza claro chapado `#EBEBEB`, **sem gradiente** |

- **Sempre fundo escuro.** Nunca fundo branco ou claro.
- O azul é a única cor de destaque. Vermelho e dourado só com significado (erro e estrelas).

### Tipografia
| Papel | Fonte | Como usar |
|---|---|---|
| Palavra-herói / títulos | **Anton** (condensada, extra pesada) | MAIÚSCULAS, entrelinha ~0,9, tracking 0; a palavra-herói ocupa quase toda a largura (até ~830 px) |
| Frase de abertura | **Playfair Display Italic** | minúsculas, ~64–72 px, azul claro; é o começo da frase que a palavra-herói termina |
| Textos de apoio | **Inter** Regular | 28–34 px, branco/cinza; **o final da frase em Inter Bold branco** |
| Rótulos | **Inter SemiBold** | MAIÚSCULAS, ~26 px, letter-spacing ~0,3 em, azul claro ("VERDADE", "ORÇAMENTO DIÁRIO") |
| @MARKETINGDOTAGENCY | Inter Medium | maiúsculas, ~20 px, letter-spacing ~0,35 em, cinza claro |
| Nomes em cards | Inter Bold ou **Plus Jakarta Sans** ExtraBold | ~34 px |
| Números | **Anton** | sempre com gradiente branco → azul, mesmo dentro de cards |

### A fórmula do texto (estrutura que se repete)
1. **Abertura em serifada itálica** (curiosidade, minúscula, sem ponto):
   *"o primeiro do Google"*, *"o cliente escolhe pelas"*, *"quanto custa anunciar no Google?"*,
   *"leva 20 anos para construir uma"*, *"o custo de não aparecer"*.
2. **PALAVRA-HERÓI** gigante com gradiente, que completa a frase: `#1`, `ESTRELAS`, `VOCÊ DECIDE.`, `REPUTAÇÃO`, `300`, `MITO`.
3. **Visual que prova a ideia** (ver abaixo).
4. **Fechamento em 2 linhas Anton**: **linha 1 branca** (preparação) + **linha 2 azul com gradiente** (a virada), **terminando com ponto ou "?"**.
   Ex.: "PEÇA AVALIAÇÃO PRA / **TODO CLIENTE FELIZ.**", "COMECE PEQUENO. / **ESCALE O QUE FUNCIONA.**",
   "QUANTAS ESTÃO INDO / **PRO SEU CONCORRENTE?**", "E 5 MINUTOS / **PARA ARRUINAR.**".
   Às vezes vem antes uma linha pequena em Inter ("Você escolheria qual?", "leva em média") ou um rótulo espaçado ("VERDADE").
5. **Texto de apoio** (opcional, 1–2 linhas): começa normal e **termina em negrito**.
   Ex.: "Caro é anúncio mal configurado. **Bem feito, ele se paga.**", "Site fora do ar, anúncio enganoso, avaliação sem resposta. **Cuide de cada detalhe.**"
6. **Rodapé honesto**: "Fonte: …", "Valores ilustrativos.", "Exemplo ilustrativo." ou "— Autor" em citações.

### Visual central (escolha 1 por post)
- **Card de vidro**: cantos ~28 px, fundo `#0E142A`→`#0B1023`, borda 2 px `#3D6EF5` com **glow azul externo** quando é o card "bom/ativo".
- **Comparação A × B** (ref 06): card ruim em cima, apagado (texto cinza, borda quase invisível, 2 estrelas) e card bom embaixo, mais largo, aceso (borda azul + glow, 5 estrelas, nota grande em Anton).
- **Interface simulada** (ref 07): rótulo espaçado, valor grande em Anton (`R$ 50` + `/dia` cinza menor), slider azul com bolinha branca brilhante, pílulas com contorno ("Pausa quando quiser", "Sem fidelidade").
- **Gráfico** (ref 08): linha azul clara com glow e área azul embaixo, linhas de grade sutis, ponto branco no pico, queda em vermelho com ponto vermelho; rótulos em Inter Bold maiúsculo (azul claro / vermelho).
- **Conta / fórmula** (ref 09): `10 × 30 = 300` dentro de um card, números em Anton com gradiente, operadores azuis, legenda pequena embaixo de cada número.
- **Objetos 3D azuis** (refs 01, 02, 05, 09, 10): esfera, cubos arredondados, rosquinha (torus), troféu. Material de plástico/vidro azul brilhante, luz suave, alguns desfocados (profundidade). Podem sair pela borda ou ficar atrás dos números.
- **Mockups** (refs 03, 04): janela de navegador com `suaempresa.com.br`, barra de pesquisa do Google, anúncio "Patrocinado", botão "Falar no WhatsApp".
- **Lista em cards** (ref 05): `01 02 03` em Anton azul + frase em Inter; etiqueta azul inclinada (~-3°).
- **Tachado** (ref 10): palavra cinza com uma linha vermelha grossa, arredondada, com glow, cruzando na diagonal.
- **Holofote** (ref 01): cone de luz atrás do objeto principal.

### Detalhes que fazem diferença
- O título gigante pode **sobrepor** o objeto 3D ou o card (camadas = profundidade).
- **Glow azul** atrás de títulos azuis e de cards ativos. Nunca sombra preta dura.
- Pontos finais em títulos são intencionais e lembram o "dot." (ponto).
- Acentos e cedilhas em Anton precisam caber: deixe espaço acima da palavra-herói.
- No máximo **~25 palavras** no post inteiro (fora a nota de rodapé).

## Temas e formatos de conteúdo
- **Estatística** com fonte (01, 09) · **Comparação** (06) · **Mito × Verdade** (10) · **Citação famosa adaptada ao negócio** (08)
- **Simulação de ferramenta** (07) · **Pergunta provocativa** (03, 04) · **Lista de sinais/erros** (05) · **Apresentação da marca** (02)
- Assuntos: Google Ads (custo, orçamento, aparecer no topo), sites que convertem, avaliações e Perfil no Google, reputação, concorrência, WhatsApp.

## Tom dos textos

- Português do Brasil, **direto, curto e provocativo**. Fala com o dono de empresa ("você", "sua empresa").
- Usa **perguntas que incomodam**: "Seu site é bonito. MAS ELE VENDE?", "Seu cliente está procurando. VOCÊ APARECE?"
- Contraste/problema → solução da dot. Ex.: "Site bonito que não gera contato é **cartão de visita caro**. A gente cria site pra converter."
- Linguagem próxima: "a gente", "pra", sem formalidade.
- Temas: aparecer no Google, Google Ads, sites que convertem, WhatsApp, concorrência, ser encontrado.
- Dados sempre com fonte citada.

## Como produzir os designs

- Gerar em HTML/CSS (1080×1350) e exportar PNG com o Playwright (Chromium já instalado).
  Fontes via Google Fonts: Anton, Inter, Playfair Display.
- Salvar os trabalhos prontos em `designs/` (ex.: `designs/2026-10-nome-do-post.png`) e o HTML-fonte junto.
- Antes de entregar, comparar lado a lado com `referencias/`: se não parecer da mesma família, refazer.

## Referências

| Arquivo | O que mostra |
|---|---|
| `referencias/01-primeiro-do-google.jpg` | Estatística com #1 gigante, troféu, holofote, frase serifada itálica |
| `referencias/02-todo-grande-resultado.jpg` | Post de apresentação, esfera 3D, trocadilho do ponto, CTA de carrossel |
| `referencias/03-mas-ele-vende.jpg` | Pergunta provocativa, mockup de navegador com botão WhatsApp |
| `referencias/04-voce-aparece.jpg` | Google Ads, barra de pesquisa e anúncio patrocinado |
| `referencias/05-3-sinais.jpg` | Lista numerada em cards, etiqueta azul inclinada |
| `referencias/06-estrelas.jpg` | Comparação Empresa A × B com estrelas (avaliações) |
| `referencias/07-voce-decide.jpg` | Simulador de orçamento diário com slider e pílulas |
| `referencias/08-reputacao.jpg` | Citação (Warren Buffett) com gráfico de subida e queda em vermelho |
| `referencias/09-custo-de-nao-aparecer.jpg` | Número gigante com cubos 3D e conta 10 × 30 = 300 |
| `referencias/10-mito-google-ads-caro.jpg` | Mito × Verdade, MITO tachado em vermelho, rosquinha 3D |

### Inspirações externas (`referencias/inspiracao/`)
| Arquivo | O que aproveitar |
|---|---|
| `alaska-3-motivos.jpg` | Título ultra-condensado enorme, objeto fotorrealista (bomba de dinheiro) sobrepondo o título, etiqueta inclinada |
| `alaska-ia-no-feed.jpg` | Título gigante atrás do personagem, letras vazadas, "?" na cor de destaque, caixa de seleção com cantos |
| `seta-direcao-certa.jpg` | Layout à esquerda, objeto 3D com luz na cor da marca, gráfico brilhando no fundo, CTA de arrastar |
| `next-mentira.jpg` | Pessoa na frente da palavra gigante "MENTIRA.", holofote azul, metáfora visual (marionetes) |
| `setup-aventura.jpg` | Personagem 3D hiper-detalhado, luz cinematográfica, partículas, textura no título |

## LinkedIn do Antônio (dono)
Guia e textos: doc https://claude.ai/artifact/M1H7shBMAP42DdADpCv7TG. Peças em `linkedin/`: `src/` (banner.html, foto.html, cases.py gera os PDFs,
render.js exporta) e `out/banner-linkedin.png` (1584×396, igual à capa do portfólio: olhinhos + "Antônio Meneghetti" em Inter Bold + subtítulo + meio-tom à direita; o dono aprovou o nome escrito). `MONTAR-PERFIL-LINKEDIN.pdf` (gerado por `src/pdf_perfil.py`) = instruções + textos para o Claude no Chrome montar o perfil. Os cases em PDF e a foto recortada da formatura foram reprovados ("ficaram feias"): o dono quer só o necessário (foto real nova, banner limpo, link do portfólio no Destaque).
Visual = o do portfólio (https://claude.ai/artifact/SzkpJxkCam8r5HVtsg2nZp): fundo #FBFBFD, meio-tom CMYK, Syne 800 (máx. ~100 px em página de 1080: é larga), Instrument Sans.
Por enquanto **só o perfil, sem posts** (pedido do dono). Experiência em sites: só a **Web Clinic** (2026); a dot. fica fora. Datas: plagio.zip 2025, PUCRS 2021–2025, Cambridge First 2019, prêmio Social Media Gov 2026. Foto do PDF = recorte simples da foto da formatura (`out/foto-perfil.jpg`), sem arte.
