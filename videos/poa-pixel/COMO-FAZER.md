# POA em pixel (Instagram de curiosidades de Porto Alegre)

Referência de formato mandada pelo dono: @floripaporpixel. O nosso é sobre **Porto Alegre**, com identidade própria
(gaúchos de boina/lenço/cuia, quero-quero mascote, Gasômetro). Não copiar personagem, logo nem roteiro deles.

**Estilo aprovado pelo dono em 28/12/2026 ("show!!!!")**, com os reels `virada.py` e `zero.py`.

## O que o dono pediu
- Ideias = curiosidade local, jovem, polêmica ou sensacionalista, contada como **história**. Fato checado.
- **Fonte NUNCA aparece no vídeo** (ficou grande e estranha): vai sempre no fim da legenda do post.
- Primeiro aprova a **imagem**; narração vem depois.
- A primeira versão (pixel art escura e realista) foi trocada: o estilo é **vivo, quadradão, contorno preto**.

## Receita visual
- Desenho em 270x480, ampliado 4x sem suavizar (1080x1920, 30 fps). Fundo em degradê pontilhado, vinheta leve.
- Uma cena a cada ~3,5 s. Título de 2 linhas (branca + amarela, fonte Jersey 15) entra com quique.
- Placas que pulam na hora da virada, legenda palavra por palavra (Jersey 10), bonecos reagindo embaixo.
- Troca de cena em colunas de blocos coloridos. A última cena faz uma pergunta A/B para puxar comentário.
- Não usar Pixelify Sans: o B parece G e o Z parece 2.

## Arquivos
- `pixel.py`: kit reutilizável (boneco, placa, título, legenda, avião, radar, luzes, transição).
- `ovni.py`: cenas e textos do reel "Iam falar que eu tô louco". Lista `CENAS` = (função, duração, título 1, título 2, legenda; `*` destaca a palavra).
- `python3 ovni.py folha 0.7 folha.png` (prévia) · `python3 ovni.py video out/arquivo.mp4` (vídeo). Precisa de `pip install numpy pillow playwright` e ffmpeg.
- `montar.py`: montador comum. Reel novo = arquivo com as cenas + `CENAS` + `rodar(CENAS)` (ver `virada.py` e `zero.py`). Mesmos comandos `folha` e `video`.
- `virada.py` (agenda) e `zero.py` (série "POA com zero reais", parte 1). Já têm prontos: palco com banda, fogos, mapa, multidão, cachorro, fachadas do MARGS, CCMQ e Iberê, feira, pôr do sol.
- `legendas.md`: legenda pronta de cada post.
- Post de agenda: conferir regra e horário na véspera (ex.: vidro proibido, mas espumante liberado).
- `vozes/`: mp3 + json com o tempo de cada palavra. `roteiro.py` é o roteiro antigo do OVNI.

## ⭐ Reel narrado com final do logo (padrão desde 28/12/2026; meta do dono: **5 vídeos por dia**)
1. Escrever a narração: uma frase curta por cena, números por extenso, gancho na 1ª frase, pergunta na última.
2. ElevenLabs `creative_generate_speech`, `eleven_v4`, 1 geração, voz **Caio** `Vo3lgHqRkD6mBfAYzAGm`, começando com direção em inglês (`[playful, witty storytelling]`). Gasta ~250 créditos por reel.
3. O status da geração devolve `words`. Salvar `vozes/NOME.mp3` e `vozes/NOME.json` (`[[palavra,início,fim],...]`, sem as palavras entre colchetes).
4. `NOME.py` com as cenas e `NARRA=(clima,[(função,título1,título2,legenda),...])`. A legenda tem que ter as mesmas palavras faladas; `*` destaca; `*1909,=4` mostra 1909 no lugar de 4 palavras faladas.
   Climas da trilha: festa, liso, misterio, triste, bola (`som.py`, 8-bit gerado por nós, sem direito autoral).
5. `python3 narrar.py NOME folha .8 folha.png` (conferir se placa não tampa rosto) · `video out/NOME.mp4` · `capa central/NOME.jpg`.
   Peças de praia e verão prontas (areia, mar, guarda-sol, cooler, mosquito): `praia.py`. Na legenda, `*texto=N` = texto que cobre N palavras faladas.
- O final com logo, "SEGUE A GENTE!" e a voz de fecho (`vozes/fim.mp3`) entram sozinhos em todo reel. Marca POA EM PIXELS pequena no topo.
- Personagem com outra voz: `dict(voz='p1',de=5,radio=1)` na cena (ver `ovni.py`; `radio` = som de rádio de avião).

## O que a referência ensina (lido no vídeo que o dono mandou, 28/12/2026)
| Post deles | Tipo | Curtidas | Envios | Salvos |
|---|---|---|---|---|
| Virada em Floripa: festa em 4 lugares, de graça | **serviço / agenda** | 5.683 | 6.980 | 1.046 |
| O bairro com nome de rato | nome curioso | 167 | 51 | 9 |
| Surfe na areia em Floripa | costume local | 59 | 8 | 2 |
| A primeira rua calçada de SC? | história | 43 | 8 | 3 |
| Um triângulo no mar? (fortalezas) | história | 6 | - | - |

- São números de um dia só, de posts com idades diferentes: servem de pista, não de prova.
- O que explode é o **útil na semana certa** (data, lugar, de graça): a pessoa manda pros amigos. Teve mais envio que curtida.
- Curiosidade dá identidade e constância. Título = pergunta ou frase estranha curta; legenda começa repetindo o gancho.
- Uma ideia por vídeo, lugar que todo mundo conhece, bichinho/objeto exagerado no centro da cena.

## Como achar ideia nova (repetir a cada leva)
1. **Agenda**: o que acontece em POA nos próximos 15 dias, de preferência grátis (prefeitura.poa.br, Jornal do Comércio). Postar 3 a 7 dias antes.
2. **Nome estranho**: bairro, rua, praça, apelido. 3. **Costume**: xis, chimarrão no calor, "bah", quatro estações num dia.
4. **História absurda**: crime, fuga, lenda, obra que deu errado. 5. **Treta**: rio ou lago, bairro superestimado.
Mistura sugerida: 2 de agenda/serviço, 2 de curiosidade e 1 de treta por semana. Checar em pelo menos uma fonte boa; lenda é dita como lenda.

## Legenda do post (modelo)
Gancho repetido + 2 ou 3 frases + pergunta + `Fonte: ...` na última linha + 3 a 5 hashtags de POA.

"Iam falar que eu tô louco." 👽 Foi isso que um piloto disse à controladora numa noite de novembro de 2022, chegando em Porto Alegre. Ele via três luzes girando em espiral desde Minas. A FAB não achou nada no radar, e astrônomos apontaram reflexo do sol em satélites como o mais provável. E tu, avisava a torre ou ficava quieto?
Fonte: Agência Estado e Olhar Digital (nov/2022). #portoalegre #poa #curiosidades #pixelart

**Rotina diária ligada:** passo a passo em `ROTINA.md`.

## ⭐ Central POA (aprovação, igual à Central Plágio)
Painel: https://claude.ai/artifact/U3bt8Cpi94oiEKzSNdVNUP (privado) · código em `central/`.
O dono aprova **20 ideias por vez**. Fluxo:
1. Claude pesquisa e checa 20 ideias, grava na coleção `ideias` (id `l<lote>-<nome>`, `status: pendente`). Modelo: `central/lote1.py`.
2. Dono toca em Aprovar ou Excluir. Claude lê com `db_query` e produz **só** as de `status: aprovado`, começando pelas que têm `prazo`.
3. Reel pronto: mandar `nome.mp4` e `nome.jpg` (capa) como arquivos do painel e criar `reels/nome` com a legenda, `status: pendente`.
4. Reel aprovado vai pro ar. Nunca postar nada sem as duas aprovações.
5. Quando acabar a fila, montar o próximo lote de 20, sem repetir tema do painel, nem os da lixeira.

Próximas ideias já checadas: `central/lote2-rascunho.md`.

## Logo: 26 com "POA EM PIXELS" escrito (fechado pelo dono em 28/12/2026: "show!!!")
Oficial: `logos/perfil-poa.png` (POA branco, EM PIXELS amarelo). Gerador: `logos/logo_final.py`. Nome da página: **POA EM PIXELS**, Instagram **@pixelspoa**.
- Levas 1 e 2 (`logos/logos.py`, `logos2.py`): dono achou o Gasômetro (4) "top", mas depois da leva 2 disse "não curti, tem que ser mais **característico**".
- Regra: nada de chaminé/cuia/boneco genérico. Desenhar o lugar real **a partir de foto** (forma, cor e detalhe que só POA tem).
- Leva 3 (`logos3.py`, 21 a 26): Usina real (laranja, frontão em degrau com janela redonda, janelões, chaminé fina) e Laçador (bronze, vincha, lenço, laço na mão, tirador com franja).
- Foto de referência: guia.melhoresdestinos.com.br e Jornal do Comércio funcionaram; Bing trouxe coisa sem relação e Wikimedia limita.

## Números de views da referência (PDF do dono, 28/12/2026)
Réveillon fez 146 mil views; o 2º fez 4.198 e metade não passou de 1,4 mil. Perfil com 637 seguidores, 19 reels em uns 6 dias, 38 a 49 s cada. Um caso só: aposta, não regra.


## Correções do dono em 29/12/2026 (valem sempre)
- **Voz inteira, sem corte**: `narrar.py` toca a gravação contínua; a cena é que se ajusta à fala. Nunca picotar frase nem usar loudnorm.
- **Variar as vozes** entre os reels do dia: Caio `Vo3lgHqRkD6mBfAYzAGm`, Elvis `zNEsdgTUa3ndwKry8Xcq`, Rafael `dX7gRq1dIvLTgUaWpEFn`, Davi `2CECaLAGTS5NRGxgbcxr`, Ana Alice `ORgG8rwdAiMYRug8RJwR`.
- **Não refazer reel já postado** nem gastar crédito com ele.
- Ideias novas vão sempre na mensagem final, não no meio do trabalho.
- `kit.py` junta os desenhos prontos (carro, ônibus, táxi, polícia, PF, prédio, cidade, água, placa, gente): `from kit import *`.
- **Central POA tem teto de 256 MB**: subir nela uma cópia leve (`ffmpeg -vf scale=540:960:flags=area -crf 26`), nunca o original; o PDF aponta pro original em `out/`. Mandar no máximo ~8 vídeos por vez.
- `pecas.py`: celular, troféu, carreta de boi, boto, jacaré, velas. A fonte não tem `º` nem `→`.
