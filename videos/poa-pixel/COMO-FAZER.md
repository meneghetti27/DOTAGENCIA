# POA em pixel (Instagram de curiosidades de Porto Alegre)

Referência de formato mandada pelo dono: @floripaporpixel. O nosso é sobre **Porto Alegre**, com identidade própria
(gaúchos de boina/lenço/cuia, quero-quero mascote, Gasômetro). Não copiar personagem, logo nem roteiro deles.

## O que o dono pediu
- Ideias = curiosidade local, jovem, polêmica ou sensacionalista, contada como **história**. Fato checado, com fonte na tela.
- Primeiro aprova a **imagem**; narração vem depois.
- A primeira versão (pixel art escura e realista) foi trocada: o estilo é **vivo, quadradão, contorno preto**.

## Receita visual
- Desenho em 270x480, ampliado 4x sem suavizar (1080x1920, 30 fps). Fundo em degradê pontilhado, vinheta leve.
- Uma cena a cada ~3,5 s. Título de 2 linhas (branca + amarela, fonte Jersey 15) entra com quique.
- Placas que pulam na hora da virada, legenda palavra por palavra (Jersey 10), tarja de fonte, bonecos reagindo embaixo.
- Troca de cena em colunas de blocos coloridos. A última cena faz uma pergunta A/B para puxar comentário.
- Não usar Pixelify Sans: o B parece G e o Z parece 2.

## Arquivos
- `pixel.py`: kit reutilizável (boneco, placa, título, legenda, avião, radar, luzes, transição).
- `ovni.py`: cenas e textos do reel "Iam falar que eu tô louco". Lista `CENAS` = (função, duração, título 1, título 2, legenda; `*` destaca a palavra).
- `python3 ovni.py folha 0.7 folha.png` (prévia) · `python3 ovni.py video out/arquivo.mp4` (vídeo). Precisa de `pip install numpy pillow` e ffmpeg.
- `vozes/` e `roteiro.py`: falas geradas no ElevenLabs para o roteiro anterior, com o tempo de cada palavra. Ainda não usadas.
