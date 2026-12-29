# Rotina diária: 5 reels por dia (ligada pelo dono em 28/12/2026)
Painel Central POA: slug `db03ba52-4a7c-4728-9f3c-b95c64e4cda8` · receita: `COMO-FAZER.md`.

1. `git fetch origin claude/eloquent-pascal-5av48z` e usar esse branch. Se faltar, `pip install numpy pillow playwright`.
2. `db_query` em `ideias` com `status == aprovado`. Pegar até 5: primeiro as que têm `prazo` chegando, depois por `ordem`. Não fazer antes da janela do `prazo`.
   **Nunca produzir ideia pendente ou da lixeira.** Se tiver menos de 5 aprovadas, fazer só as que tem e dizer quantas faltam.
3. Reler a fonte de cada ideia antes de narrar. Agenda, preço e horário: conferir de novo no dia. Não confirmou, pula e avisa.
4. Fazer cada reel pela receita "Reel narrado": 1 geração de voz por reel. Se a geração falhar, não repetir às cegas: ver o status e o saldo.
5. Conferir a folha de quadros (placa não tampa rosto, texto certo) e o vídeo (1080x1920, com áudio, uns -16 LUFS).
6. Subir `nome.mp4` e `nome.jpg` no painel (`list_files` antes; só acrescentar), criar `reels/nome` com legenda e fonte, `status: pendente`, e passar a ideia para `status: feito`.
7. Pôr as legendas em `legendas.md`. Commit do código, vozes e capas (vídeos em `out/` vão junto: o PDF de agendamento baixa pelo link público do GitHub) e push no branch acima.
8. Se sobrarem menos de 10 ideias pendentes, pesquisar e checar mais, até completar 20 (`central/lote2-rascunho.md` primeiro), sem repetir tema do painel.
9. **PDF para o Claude no Chrome** (igual à Plágio, pedido do dono em 28/12/2026): `python3 agendar.py "terça 29/12/2026" agendar/POA-29-12.pdf nome=11:35 nome=13:10 ...`
   5 horários no próprio dia, com pelo menos 1 h entre eles, variando de um dia pro outro (faixas 11h30-13h30 e 17h-21h30). Só depois do push, e testar se os links baixam.
   O reel da rotina ainda está pendente: avisar que ele deve ver os vídeos antes de mandar o PDF. Reel recusado sai do PDF.
10. Mandar no chat o PDF, os vídeos e um resumo curto. Não postar em lugar nenhum: quem agenda é o dono, com o Claude no Chrome.
    O pedido pro Claude no Chrome já vai escrito no topo do PDF: o dono só anexa e envia. Nunca mandar texto separado pra ele colar.
