# ATO Tour de Verão: site, app e ranking geral (Vercel)

Esta pasta vira o site do jogo. Ela tem:
- `index.html`: o jogo (gerado por `build.py` a partir de `../jogo/index.html`). Não editar à mão.
- `telao.html`: abre em `/telao`. Ranking ao vivo dos 4 minijogos pra TV ou telão do DJ, com QR code pra galera jogar.
  `/telao?demo` mostra dados de mentira (pra testar sem banco).
- `api/ranking.js`: guarda e devolve o TOP 10 de cada jogo (Upstash Redis).
- `manifest.webmanifest`, `sw.js`, `icones/`: versão app. Instala na tela de início, abre em tela cheia e funciona sem internet depois da 1ª visita.

## Colocar no ar (uma vez, uns 5 minutos)
1. Entra em vercel.com com a conta do GitHub.
2. **Add New → Project** → importa o repositório **DOTAGENCIA**.
3. Em **Root Directory** clica em Edit e escolhe `ato-creative/app`. Framework: **Other**. Não precisa de build command.
4. **Deploy**.
5. O código está no branch `claude/loving-franklin-c8o6kc`. Ou junta (merge) esse branch no principal, ou em **Settings** procura
   **Production Branch** e coloca `claude/loving-franklin-c8o6kc`.
6. Ranking geral: no projeto, aba **Storage → Create Database → Upstash for Redis** (plano grátis) → **Connect** no projeto.
   A Vercel cria sozinha as variáveis do banco. Depois vai em **Deployments** e clica em **Redeploy** no último.
7. Testa: abre o site no celular, joga um minijogo, bota as iniciais. Abre `/telao` no computador: teu nome aparece lá em até 8 s.

## Depois de mudar o jogo
```
python3 ato-creative/app/build.py
```
Faz commit e push: a Vercel publica sozinha. O `sw.js` muda de versão a cada build, então quem já instalou recebe a versão nova.

## Bom saber
- No link do Claude o jogo continua só com o TOP 5 do aparelho. O ranking geral, o botão BAIXA APP e a tela cheia só ligam no site da Vercel.
- O botão **BAIXA APP** aparece na capa quando o celular deixa instalar (Android/Chrome). No iPhone ele mostra como fazer: Compartilhar → Adicionar à Tela de Início.
- Quem entra no ranking: quem bater o TOP 5 do aparelho ou o TOP 10 geral daquele jogo. Iniciais de 1 a 3 letras.
- Proteção básica: pontuação máxima por jogo, só letras A–Z e no máximo 12 envios por minuto por internet. A pontuação vem do celular,
  então alguém muito esperto consegue mandar um número falso. Pra festa, serve. Se aparecer bagunça, dá pra limpar no painel do Upstash (Data Browser → chaves `ato:rank:*`).
