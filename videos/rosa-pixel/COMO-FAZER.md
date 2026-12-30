# ROSA EM PIXELS (Instagram de curiosidades da Praia do Rosa)

Mesmo formato do POA em pixel: ler antes `../poa-pixel/COMO-FAZER.md`. Aqui ficam só as diferenças.

- `rosa.py` = peças do Rosa (baía dia/noite/tarde/cinza, morro, BR, casa, baleia, fusca, prancha, caixa de som, gelo, imperador a cavalo, hippies, trio fixo).
- `narrar.py` usa o motor do POA com logo, vozes e fecho daqui: `python3 narrar.py REEL folha .8 x.png | video out/REEL.mp4 | capa capas/REEL.jpg`.
- `baixar_vozes.py` salva mp3 e tempos das palavras. `render.sh` renderiza vários. `agendar.py` faz o PDF único para o Claude no Chrome.
- Logo provisório: `logos/perfil-2.png` (baleia). Se o dono escolher outro, trocar `n.LOGO` em `narrar.py` e renderizar de novo.
- Fatos conferidos e links em `pesquisa.md`. Legendas em `legendas.md`.

## Regras do dono
- **Mostrar a lista de ideias primeiro**; só fazer as que ele escolher.
- Reel de virada ou estrada **começa já falando "virada no Rosa"**, na voz e no título.
- Nunca postar na @pixelspoa nem na @plagio.zip: é outra página.
- Lenda é lenda: dizer na legenda, sem inventar fonte.
- Informação de estrada/segurança: conferir se vale para o Rosa mesmo. O km 264 da BR-101 é acesso de Garopaba; o trevo do Rosa é no km 273/274.
