# Histórias do litoral: animações de 40 s com o Fusca (three.js, cartoon)

Pedido do dono: "com tudo que você aprendeu de como eu gosto, crie uma animação com todos esses atributos exatos do Fusca
para contar a história, no máximo 40 s" + "procura outras 2 histórias polêmicas, loucas ou de terror e faz".

Animações 3D ao vivo: `index.html` (menu) → `bruxas/`, `ilha/`, `navio/`. Artifact: https://claude.ai/artifact/SWyGVfucJPFwWgewHFgWto
Vídeos 9:16 (720×1280, 30 fps): `videos/*.mp4`.

| História | Fonte | Tom |
|---|---|---|
| A lenda das bruxas (Praia do Rosa) | lenda açoriana registrada no litoral de SC (bruxas roubam a canoa do pescador e vão até a Índia numa noite) | terror cartoon |
| A ilha fantasma (Praia da Vila, Imbituba, 2012) | Sulinfoco, 07/08/2012: moradora fotografou uma "ilha" que sumiu às 15h; teorias: Itacomi, monoboia da Petrobras, submarino, ET | louca/polêmica |
| O navio fantasma (Farol de Santa Marta, Laguna, 1879) | NSC Total: brigue sueco Oscar chegou sem ninguém, com pão e bolacha intactos; tripulação salva por navio inglês | terror real |

Pesquisa: não existe "história de terror" documentada só da Praia do Rosa; usar lenda regional ou caso real noticiado e citar.
Casos de afogamento reais (notícias de 2024/2025) NÃO viram entretenimento.

## ⚠️ Críticas do dono à 1ª leva (corrigir sempre)
- **Não começar toda história com a cena do Fusca** ("kkkk"). Cada história abre no próprio mundo dela; o Fusca entra no meio ou no fim.
- **Nível de detalhe do centrinho é o mínimo**: "tá muito simples, tem que ser bonito, detalhado". Cenário próprio da história,
  modelado com o mesmo capricho da rua do Rosa (muitas peças, texturas, luzes quentes × frias, névoa, chuva, reflexos, sombras).
  Céu chapado, mar listrado e objeto feito de 3 caixas foram reprovados.
- Ele prefere **uma história bem feita** a três simples. Sombria de verdade.

## Navio fantasma v2 (`navio2/`, resposta às críticas)
- Mundo próprio: `praia.js` guarda `antigos=S.children` e o roteiro esconde o centrinho inteiro.
- Mar de verdade: malha 300×300 que segue a câmera, ondas somadas (mesma conta em JS `ondaJS` pro navio boiar), espuma em crista e nas pedras,
  fresnel, clarão do raio, facho do farol varrendo a água. Céu de tempestade em ruído fbm iluminado por dentro; raios em tubo HDR com galhos.
- Terreno do cabo por função de altura (`TER`), vila açoriana (casas caiadas, telha, janelas quentes tremulando, redes, canoas, muro, capela).
- Brigue lofteado (tabuado, cobre abaixo d'água, tombadilho, corrimão com balaústres, gurupés, âncoras, turcos vazios, 6 velas rasgadas
  com alphaMap balançando, cordame com enfrechates, leme girando sozinho). Cabine interna separada (mesa posta, beliches, carta náutica…),
  lampião do pescador com sombra (key spotlight) e fantasmas que só aparecem no clarão.
- **Retrato 9:16 estreita o campo horizontal**: FOV por plano (45 close, 50–58 aberto, 64 interior), senão tudo parece colado.
- Câmera e personagens: conferir o terreno (`node ter.js` imprime a grade de alturas) pra não cair dentro de casa, pedra ou rede.

## ⚠️ "Coisa atravessando a outra" (reprovado no v2) — checklist antes de renderizar
O dono reclamou de take bugado. Antes de cada render: **folha a cada 0,5 s do vídeo inteiro** (`ffmpeg -vf fps=2`) e caçar:
- mar atravessando casco/convés → ondas amortecidas numa elipse em volta do navio (`navU` no shader) + navio boiando pouco;
- navio dentro das pedras → pedras posicionadas fora da pegada do casco encalhado (`noCasco`);
- personagem saindo de dentro de casa/muro/convés → começar na porta (`localToWorld` com `updateMatrixWorld` antes!), subir pelo costado e passar por cima da borda;
- câmera dentro de parede/casa/coluna e braço/lampião cruzando a lente → conferir posição de câmera × objetos de cada plano;
- objeto preso em membro gira junto (lampião de lado) → corrigir a rotação no mundo a cada quadro (pendurado de pé);
- clarão estourando branco → raio mais fraco em parede caiada e pedra.
Render final em **1080×1920**.

## ⭐ Acabamento de estúdio (v5 do navio, pedido do dono: "mais detalhes" + upgrade visual completo)
Tudo no começo do `roteiro.js` (bloco "ACABAMENTO DE ESTÚDIO"), reaproveitável em qualquer história:
- **Antisserrilhado real**: `composer.reset(WebGLMultisampleRenderTarget 4x HalfFloat)`. O `antialias:true` do canvas NÃO vale no composer.
- **Profundidade de campo**: ShaderPass com disco de Vogel (24 amostras) lendo `rtProf`. Foco = distância câmera→alvo; abertura por plano (`ABERT`).
  ⚠️ ShaderPass **clona** as uniforms: textura de render target tem que ser religada depois (`dof.uniforms.tProf.value=rtProf.texture`), senão tudo borra.
- **Gradação de cor** no passe final: aberração cromática nas bordas, ACES, sombras petróleo + luzes âmbar, curva S, saturação, vinheta, grão fino e dither.
- **Câmera**: `ez()` (mistura linear + smootherstep) em todos os planos e respiração de câmera na mão leve no alvo.
- **Detalhe no cenário**: escotilha de ripas de verdade, malaguetas com cabos, verga quebrada com vela caída, poças que refletem, balde, remo,
  corrente, algas na amurada, bitácula; na cabine diário de bordo, tinteiro e pena, relógio de bolso, baralho e vela recém-apagada soltando fumaça;
  varal balançando na vila; borrifo das ondas nas pedras; fantasmas com shader de borda (fresnel) + linhas de varredura.
- **Som** (`fonte/som_navio.py`, numpy+scipy): chuva (abafada dentro da cabine), vento, mar, trovão em cada raio, batida, rangidos, drone e golpe no susto.
  Junta com `ffmpeg -i mudo.mp4 -i som.wav -c:v copy -c:a aac`.
- Ferramentas de câmera: `fonte/cap2.js` (testa várias posições de câmera num plano) e `fonte/dbgimg.js` (render com JS de depuração).

## Como é montado
- Base = a cena do Fusca (`animacoes/fusca-rosa/`): mesmo carro SDF, toon + contorno, HDR bloom, motion blur, reflexo, partículas GPU.
- `fonte/build.py <história> <pasta>` lê `fusca-rosa/index.html` e injeta: céu em domo com degradê (`ceu.js`), praia/mar/adereços
  (`hist/<h>/praia.js`, ANTES do pass cartoon pra ganharem contorno) e o roteiro (`hist/<h>/roteiro.js`, troca o loop de animação).
- `Math.random` com semente fixa (mesma cena toda vez). `?cap` na URL = modo gravação: `window.renderAt(t)` desenha o segundo exato.
- `node fonte/cap.js <pasta> '1,5,9' saida.png` = folha de quadros pra revisar; `node fonte/video.js <pasta> saida.mp4 30 720 1280`
  = vídeo (≈0,7 s por quadro no swiftshader, ~40 min por vídeo; rodar em segundo plano, um de cada vez).
- Roteiro = tabela de tempos: legendas (Baloo 2 800 com contorno, palavra-chave colorida), planos de câmera por intervalo
  (corte seco zera o motion blur), estados de luz (luz da rua, "verde" da lua, "dia") e personagens com papéis por tempo.
- Cartela final em Creepster + lugar + fonte do caso. Fusca sempre aparece no começo (chegando) e no fim (piadinha: chapéu de bruxa
  na prancha / pulinho ao ver a ilha / farol falhando com o navio fantasma no horizonte).

## Bonecos (gente.js) ganharam
`criaPessoa(seed,papel,op)`: op = pele, cab, cabelo, cam, bx, baixo, larg, alt, `bruxa` (chapéu torto, nariz com verruga, olho amarelo,
saia longa, dente), `palha` (chapéu de pescador), `barba`. Expressões novas: `medo` (olho pequeno, tremendo), `risada`.
Papéis novos: voa (sentada na vassoura), rema, aponta, assusta, olhaCima, coca (coça a cabeça), esconde, tonto, segura.
`window.toonK(k)` clareia todos os bonecos (noite .32, dia .6).

## Erros que já aconteceram (checar)
- Gente com z < -100 é "teleportada" pro começo da rua pelo loop dos pedestres: personagem de cena fica em z ≥ -100 ou fora da lista.
- Céu/lua/halo claros demais lavam tudo: céu noturno 0x020309→0x0b0920, halo fraco, areia escura (#8a7048) à noite.
- Bruxa/canoa pequenas na frente da lua: passar a 20-60 m da câmera e cruzar DE LADO (perfil), não indo embora.
- Brilho do mar (faixas brancas) vira "zebra" perto da câmera em cena sem lua: reduzir `brilho`.
- Nome de variável repetido entre a base e a história (`est`, `facho`, `VERDE`) quebra a página: conferir no console.
- Pular direto pra um tempo (preview) com estado que só é calculado em quadros anteriores (rotação do navio): calcular sob demanda.

## ⭐ v6: personagens com rig e render de cinema (navio fantasma)
O dono pediu: "rigged characters, eles tão duros" + ruído procedural, mapa de normais/rugosidade, AO, céu HDRI,
sombra suave, reflexo planar, dispersão de luz, luz volumétrica, motion blur e correção de cor "pra virar filme".
(Obs.: o prompt dele dizia "em C", mas o projeto é JavaScript/three.js.)
- **Rig** (`fonte/hist/navio2/gente.js`): juntas de punho (`pu`) e tornozelo (`tz`); `anda(t,olhar)` = pose base + camadas
  (balanço do quadril, contra-rotação do tronco, cabeça estabilizada, rolagem do pé, braço com atraso, respiração,
  peso trocando no parado, cabeça olhando em volta) + suavização exponencial de todas as juntas (14/s ao trocar de papel,
  30/s normal). Papel novo `escala` (subir a amurada alternando braços e pernas).
- **Estúdio** (`fonte/hist/navio2/estudio.js`, injetado pelo `build.py` depois do roteiro):
  - cenário volta a ser PBR (praia guarda o material original em `M0` antes da conversão cartoon); personagens seguem cartoon;
  - ruído 3D fbm no shader (cor de cavidade, normal perturbada, rugosidade variável, superfícies molhadas + poças) e
    normal/rugosidade derivadas das texturas por Sobel;
  - HDRI Poly Haven (`kloofendal_overcast_puresky`) embutido em base64 (`hdri.js`) → PMREM (iluminação) e nuvens do céu;
    `envMapIntensity` baixíssimo (.07 fora, .015 na cabine) senão vira dia;
  - VSM (sombra suave), SAO, in-scattering analítico dos lampiões + névoa iluminada pelo relâmpago (CUIDADO: sem limite
    o lampião perto da câmera estoura tudo de branco; h mínimo .35 e compressão `ins/(1+ins*.25)`);
  - buffer de velocidade por objeto (matriz anterior por objeto) → motion blur 16 amostras, obturador 180°; também dá
    a profundidade linear para DOF/AO/névoa;
  - Reflector nas poças do convés com respingos; grade de filme AgX + look de cópia + halation (tinta quente no bloom) + grão;
  - render em 24 q/s. Testar movimento com `fonte/clip.js dir t0 t1 fps out.mp4` (render sequencial).

## ⭐ v7: críticas da v6 ("bonecos robóticos, a água não vê as pedras, tudo quadrado")
- **Membros contínuos** (`gente.js`, bloco MEMBROS CONTÍNUOS): os segmentos rígidos ficam invisíveis (só servem de
  esqueleto) e cada braço/perna vira UM tubo de anéis atualizado por quadro sobre uma Bézier que passa exatamente pelo
  cotovelo/joelho (ponto de controle = 2·junta − média das pontas). Cor por faixa (manga/pele, calça/pele) em vertex color.
  Tronco e quadril torneados (Lathe, seção oval) + esferas no ombro e no quadril. Índices dos triângulos: `a,b,c / b,d,c`
  (ao contrário, a face fica pra dentro e o contorno cobre o boneco de preto).
- **Mar que vê as pedras**: no passe de profundidade, render 1 sem o mar → `rtFundo`; depois só o mar (layer 1) por cima.
  O shader do mar compara a própria profundidade com a do fundo: espuma colada (dz pequeno), anéis de ressaca indo e
  vindo e água rasa mais clara. Filtro NEAREST e rejeição de borda de silhueta (vizinhos com salto grande), senão aparece
  uma linha fina contornando o casco embaixo d'água. Some com a distância (> 25 m).
- **Bug achado**: Sprites (brilhos/névoa) entravam no passe de profundidade como placas opacas → estragavam AO, névoa e
  DOF. Esconder `isSprite`/`isLine` junto com os transparentes. Ferramenta: `fonte/dbgrt.js` mostra o buffer de profundidade.
- **Nada quadrado**: no cenário, toda `BoxGeometry` vira `RoundedBoxGeometry` (raio 22% do menor lado, máx. 6 cm),
  cilindros/tubos/toros ganham mais lados, dodecaedros viram pedra orgânica (1126 malhas trocadas). Cone de 4 lados
  (telhado) fica como está.

## ⭐ A ilha proibida · Ilha do Arvoredo (aprovada: "foda demais")
Vídeo: `videos/ilha-do-arvoredo.mp4` (1080×1920, 40 s, com som) · página: `arvoredo/` · fonte: `fonte/hist/arvoredo/` · quadros: `quadros-arvoredo.png`.
Escolha de tema: curiosidade sombria **real** de SC (o dono pediu "mais atual" e engajamento), legenda fiel às fontes (ICMBio, REBIO 1990).
- Montagem: `fonte/mk.sh` junta `praia_base + texturas_casa + praia_ilha + praia_ilha2 + praia_fundo` → praia.js e `acab + roteiro_corpo (+part)` → roteiro.js, depois `build.py`.
- Ilha por heightmap `TER(x,z)` (elipse + esporão + sela + lóbulo de laje), floresta instanciada com vento, farol de 1883 com lente de Fresnel girando, casas dos faroleiros, pedra com gravuras (canvas → cor + normal), sambaqui com corte de conchas, barco com pescadores (papel `leme`).
- Mundo submerso separado (`cabine` em z=-420): fundo entre paredões, cardume instanciado, tartaruga, baleia-franca, plâncton, cáusticas, janela de Snell.
- Erros desta vez: árvore/terreno na frente da câmera (checar com raycast do centro da câmera); a **superfície vista de baixo** fazia linha dura no horizonte → esmaecer pra cor do fog (`supU.fogc/fogd`), domo com a mesma cor; objetos com depthWrite entram no buffer de profundidade da névoa.
- Fluxo combinado com o dono: **prévia em 360×640 com som (~20 min) → ok → final 1080**. Som sintetizado: `fonte/som_arvoredo.py`.

## A maré da Barra · Barra da Lagoa (60 s, ficção de terror)
Vídeo: `videos/mare-da-barra.mp4` (1080×1920, 60 s, com som) · página: `barra/` · fonte: `fonte/hist/barra/` · quadros: `quadros-barra.png`.
Pedido do dono: "pega uma história de terror foda e adapta pra SC". Escolhida: *A Sombra sobre Innsmouth* (Lovecraft, 1936, domínio público).
O cartão final credita como ficção inspirada no conto.
- Montagem: `fonte/mk_barra.sh` junta `praia_base + texturas_casa + barra_terra + barra_vila + barra_fundo` → praia.js. Saída em `$OUT` (padrão `/home/user/barra`).
- Cenário:
  - canal da Barra com `CW(x)` e `CZ(x)`, ponte pênsil com tábuas que afundam com o peso, molhes, costão e morro;
  - vila de casas caiadas e a pousada com sacada, postes com luz, trapiches, barcos e canoas;
  - rede do arrastão com boias, cordas e peixe instanciado, e a mancha do cardume no shader do mar (`cardP`).
- Gente (`gente.js`):
  - `op.peixe` dá olhão sem piscar, boca de fenda e guelras;
  - `op.guelras` deixa as guelras escondidas, e `userData.guelra` e `olhoK` fazem a transformação;
  - papéis novos: `puxa`, `nada` e `ajoelha`.
- Fundo: a COISA com 14 tentáculos animados no vertex shader e o olho em shader (esclera com veias, íris que brilha, pupila em fenda, pálpebras com `abreOlho`). Lampiões afundando.
- Render final em 4 pedaços paralelos cortados nos limites dos planos: `fonte/vchunk.js`. Assim o motion blur não quebra no meio de um plano.
- Som: `fonte/som_barra.py`. O grito "Tainha!" é sintetizado por formantes. Usar `uniform_filter1d` no `sm`, porque `np.convolve` em 60 s trava.
- Erros desta vez:
  - nome repetido com o código base (`postes`, `tabuas`) e uso de `V`/`lerp` antes de existirem: renomear e criar `V3`/`lerp3` no cenário;
  - câmera de costas pro personagem e foco errado no dolly (abertura do DOF alta demais).
