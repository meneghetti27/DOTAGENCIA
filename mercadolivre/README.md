# Painel de vendas no Mercado Livre (fornecedor envia direto)

Rodar (só precisa de Python 3): `python3 app.py` e abrir http://localhost:8765
Testes: `python3 teste.py`

1. **Fornecedores**: importar a planilha (`catalogos/dinka-amostra.csv` = 40 produtos reais lidos em 22/12/2026).
2. **Produtos**: o painel calcula o preço mínimo para a margem; pesquisar no ML e digitar o preço de lá.
3. **Anúncio**: revisar título, preço e descrição e aprovar.
4. **Vendas**: registrar a venda, aprovar a compra, comprar no fornecedor com a etiqueta do ML, marcar o despacho.

## Ainda NÃO faz
Publicar no ML, receber vendas sozinho, baixar etiqueta, comprar no fornecedor sozinho. Falta a conta e o aplicativo do ML.

## Fornecedores pesquisados (22/12/2026)
| Fornecedor | Etiqueta do ML | Condições | Origem da informação |
|---|---|---|---|
| Revenda de Calçados (revendadecalcados.com.br, Jaú/SP) | Aceita | Mínimo 1 par; +10% no custo; pago até 13h sai no mesmo dia; origem da etiqueta em Jaú/SP; a nota é sua. Taxa de adesão de R$ 200 citada por blog | Site deles |
| Silkdrop (silkdrop.com.br) | Integrado | Sem CNPJ; ~R$ 79,90/mês; mais de 1.000 produtos; já publica e libera etiqueta | Site deles |
| Loja Dinka (dinka.com.br) | Confirmar | Catálogo variado; bloqueia leitura automática por programa (403): pedir planilha ou liberação | Site deles |
| Dropify | Citado como aceito | CNPJ e IE; a partir de R$ 149/mês | Blogs |
| DSLite | Confirmar | PJ R$ 189/mês; API, XML e planilha | Blogs |

### Reputação (pesquisada em 22/12/2026; CNPJs não conferidos na Receita)
- **Loja Dinka** (São Paulo/SP, CNPJ 27.333.405/0001-06 no site): "não recomendada" no Reclame Aqui, ~18% de resposta. **Evitar**; amostra só para teste.
- **Silkdrop** (DOMUZZI LTDA, CNPJ 50.760.725/0001-56 no site): domínio com ~3 meses, sem histórico, 2 de 5 no detector do Reclame Aqui. Não pagar plano longo.
- **Revenda de Calçados** (Jaú/SP, CNPJ 08.063.773/0001-29 no site): poucas reclamações, quase todas de 2015/2016. Fazer compra de teste antes.

## Pedido do dono: só produtos que vendem bastante
Começar pelos mais vendidos do ML (`/highlights/MLB/category/{id}`, top 20) e buscas em alta (`/trends/MLB`), depois achar fornecedor.
Os dois exigem o acesso da conta do ML.

## Regras do cálculo
- Margem sobre o **preço de venda**. Comissão 12% e imposto 6% são suposições: mudar em Ajustes.
- Frete: tabela 2026 em `taxas.py`, de fonte secundária. Cubagem (C×L×A/6000) conta quando passa do peso.
- "Estoque" da Dinka é o limite do carrinho, não o estoque oficial.
- Não disfarçar robô para furar bloqueio de site.
