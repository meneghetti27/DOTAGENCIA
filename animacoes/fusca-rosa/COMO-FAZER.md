# Animação 3D em código: Fusca no centrinho da Praia do Rosa

Página: https://claude.ai/artifact/Xb3KCKufzWSeofQAtmVPNC · Código: `index.html` (three.js r128, tudo num arquivo só).

## O que o dono pediu (histórico)
1. v1 ilustração 2D em SVG na praia → reprovada: **"tem q ser 3D"** e "o centrinho não se parece assim".
2. Pesquisar fotos reais antes de modelar (Wanderlog do Centrinho). O centrinho é: rua estreita de calçamento,
   lojinhas baixas de madeira com deck e toldo, postes de madeira com muitos fios, luz de sódio laranja, palmeiras, gente à noite.
3. Fusca com formas simples (esferas) parecia bolha → reprovado. Pediu "mais realista" **feito com código** (não baixar modelo).
4. Depois: HDR + bloom e motion blur; materiais PBR; luz volumétrica nos postes e faróis; **geometria procedural** melhor, **emissive lighting**, **planar reflections**, **GPU particles**.

5. **"a forma do carro ainda está longe de um carro real, curvas tortas; as pessoas estão horríveis"** → refeito do zero (abaixo).
   Fazer autocrítica olhando o objeto sozinho em `estudio.html` (fundo neutro, 4 ângulos) ANTES de pôr na cena.

## Fusca bom: SDF + surface nets (`carro.js`)
- Descrever o carro como campo de distância: elipsoides (banheira, cabine, traseira, 4 para-lamas com extensão) unidos com
  **smooth-min** (fusão lisa tipo chapa estampada), laterais retas e tumblehome com **smooth-max**, caixas de roda = cilindro subtraído.
- Malha por **surface nets** (grade 2,2 cm) + 3 passos projetando cada vértice na superfície exata; normal = gradiente do SDF (curva perfeita).
- Vidros = casca 1,2 cm fora da lataria ∩ regiões das janelas (lateral em elipse acompanhando o teto, coluna B, coluna A inclinada,
  para-brisa, vigia) com `polygonOffset`. Erro que custou caro: sinal invertido no corte da coluna A apagou a janela toda.
- Proporções reais: 4,07 × 1,54 × 1,50 m, entre-eixos 2,40, roda Ø 0,66, para-lamas mais altos que o capô, faróis no topo do para-lama.
- Lição: loft de fatias (versão antiga) dá ondulação e emenda; peças separadas coladas não parecem chapa.

## Pessoas: ESTILO CARTOON APROVADO (`gente.js`, referência `referencia-boneco-aprovado.png`)
O dono reprovou pessoas "realistas" de manequim ("feias, sem movimento, sem expressão, todas iguais") e mandou como referência
um boneco cartoon: **cabeção redondo, olhos grandes com pupila, contorno preto, sombra chapada, mãos redondas**. Deixar assim.
- Material `MeshToonMaterial` com degradê de 3 faixas (NearestFilter). Contorno = cópia do mesh com `BackSide` preto empurrada pela normal
  (`onBeforeCompile`: `position + normal*0.014`). Em cena noturna HDR: cores × `window.TOON_K=.32`, senão estouram no bloom.
- Rosto: olhos (branco + pupila + pálpebra que pisca), sobrancelhas que mudam com a expressão, nariz, boca (sorriso em arco ou boca
  aberta que mexe falando). Expressões: sorri, surpreso, fala, neutro. A cabeça vira pra olhar o Fusca quando ele passa perto.
- **Olhos (o dono achou estranhos 2x)**: NÃO usar bola branca saltada com pupila esférica e pálpebra de pele. Certo: oval branco
  achatado e afundado no rosto (girado ±0,32 para acompanhar a cabeça), **pupila = disco preto grande** (~48% do olho) com **brilho branco**,
  contorno preto, sobrancelha arredondada; piscar = escala Y do olho inteiro; pupila desliza para olhar o alvo. Tamanho do olho varia por pessoa.
- **A cena inteira no mesmo estilo** (era isso que ele queria, a referência é um mundo cartoon, não só o boneco): depois de montar a cena,
  trocar todo `MeshStandard/Physical` por `MeshToonMaterial` (mesma cor/mapa/emissivo) e pôr contorno: casco invertido em peça lisa
  (carro, palmeira) e `EdgesGeometry` em peça reta (lojas, postes). Cromado ×0,38 senão estoura no bloom. Pular pessoas, espelho e instâncias.
- **Rodada "dá pra fazer melhor"**: menos névoa e bloom (cartoon pede cor limpa: fog .012, cone dos postes .45, bloom .6/limiar 1.2);
  vitrines com **prateleiras de produtos coloridos com contorno** desenhadas em canvas (pranchas na surf shop, roupas na moda), porta colorida
  com maçaneta; **toldos listrados** (cor da loja + creme) com bambinela; lua chapada com contorno e crateras, nuvens chapadas roxas;
  pintura do carro ×0,42 no toon (senão a luz quente desbota pra verde-água). Plano da vitrine tem que ficar NA FRENTE da moldura.
- **Rodada 2 de melhoria**: textura realista (madeira PBR, pedra) destoa do cartoon → **fachadas pintadas coloridas** (paleta pastel forte)
  com tábuas de traço preto, rodapé escuro e beiral creme; **pedras com contorno** e brilho chapado; **vidro com faixas brancas diagonais**
  (shader no vidro usando a posição do objeto); objetos de rua criados ANTES do pass cartoon (ganham contorno): pranchas encostadas,
  vasos com flores, bancos, placa "PRAIA →".
- Variedade por semente: corpo (largura/altura), 6 tons de pele, cabelo (curto, topete, black power, comprido, coque, rabo, careca, boné),
  camiseta, calça/short/bermuda/saia, tênis.
- Comportamentos: anda (perna, joelho, braço oposto, quique, giro do tronco), conversa em dupla de frente (gesticula, cabeça balança),
  celular (olha pra baixo, celular na mão), acena pro carro. Braços e pernas grossos como na referência.

## Técnicas (copiar nas próximas)
- **Geometria procedural por loft de superelipses** (`loft()`): o objeto é descrito por "fatias" `[z, meia-largura, topo, base]`;
  interpolação suave entre fatias; superelipse com expoente `p` (2 = redondo, 4 = quadradão). Modo `cupula` = metade de cima com base reta
  (cabine, para-lamas). Recorte de roda = função `bot(z)` com equação do círculo. Vidro = cúpula escura; teto/colunas/cintura = mesma
  cúpula escalada 1.012 só nas faixas `t0..t1` ou `z0..z1`.
- Pneu = `LatheGeometry` de um perfil + sulcos deslocando vértices pelo ângulo. Cenário (lojas, postes, palmeiras, fios em Bézier) gerado com aleatório.
- Texturas por canvas: calçamento, madeira, **placas neon** (texto com `shadowBlur` em camadas), máscara de poças.
- **Emissive + bloom**: `UnrealBloomPass` (força .85, raio .5, limiar .82) + `GammaCorrectionShader` no fim. Vitrines com emissive baixo (.55),
  senão estoura. Varal de lampadinhas = `InstancedMesh` com `instanceColor` acima de 1 (pisca). Facho do farol = cone aberto aditivo opacidade .07.
- **Reflexo planar**: `THREE.Reflector` logo abaixo do chão + calçamento semitransparente (opacidade .72) com `alphaMap` de poças.
- **Partículas na GPU**: `Points` + `ShaderMaterial`; movimento no vertex shader só com `uniform t` (garoa em `mod()` presa à câmera,
  vaga-lumes com seno e piscar, anéis de respingo no chão). Mistura aditiva, `depthWrite:false`.
- **Luz volumétrica**: cone aberto (`ConeGeometry` sem tampa, ápice na lâmpada) com `ShaderMaterial` aditivo: intensidade =
  `|normal·visão|^1.6` (mais forte no miolo) × queda com a distância do ápice × névoa de ruído 3D animada. Postes (força 1.0) e faróis (1.0), cada um com um 2º cone estreito por dentro (miolo). O dono achou a 1ª versão (.6) fraca demais: fazer bem visível. Gotas de garoa brilham dentro dos fachos.
- **Materiais PBR procedurais**: mapas gerados em canvas → `normalDe(altura, força)` (Sobel) vira normal map.
  Calçamento: cor + altura (pedra abaulada) → normal + rugosidade (vãos molhados = baixa) + AO (precisa `uv2`). Madeira: veios por seno + frestas.
  Pintura: `MeshPhysicalMaterial` metalness .55 + verniz (clearcoat 1, rugosidade .03) + normal de flocos. Cromo metalness 1 / rugosidade .06;
  pneu com `sheen` (no r128 `sheen` é uma `THREE.Color`, não número).
- **HDR + bloom**: composer com alvo `HalfFloatType` (valores > 1 não estouram); tirar o `toneMapping` do renderer e fazer no fim
  um `ShaderPass` próprio: ACES + exposição + vinheta + gama 2.2. Emissivos em HDR (neon 4, faróis 9, lâmpadas 8, varal ×2.4) e bloom com
  limiar 1.0 (só brilha o que é mais claro que branco).
- **Motion blur de câmera**: profundidade num alvo à parte (meia resolução, `MeshDepthMaterial` RGBA, espelho escondido nessa passada);
  shader reconstrói a posição do pixel com a inversa da câmera atual, reprojeta com a câmera do quadro anterior e faz 12 amostras na
  direção do movimento (limite .04). Zerar no "Ver de novo" para não borrar o corte.
- Câmera: atrás → lateral → órbita; suavizar com `1-exp(-dt*5)` (independe do FPS). Raio lateral ≤ 4.6 para não entrar nas lojas.

## Armadilhas
- `S.environment = PMREM.fromScene(S)` com a cena inteira deixou tudo preto: usar um mini-cenário só com painéis de luz.
- Muitas `PointLight` (uma por lâmpada) quebram o shader: lâmpadas só emissivas, PointLight só nos postes.
- `CapsuleGeometry` não existe no r128.
- Teste local sem GPU (Playwright `--use-angle=swiftshader`) fica mais lavado e lento que no navegador real.
