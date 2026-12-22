"""Preço e lucro no Mercado Livre. Todos os valores em CENTAVOS.

Tabela de frete (Coleta/Agência, reputação verde ou sem reputação) publicada por
nacao.digital/blog/taxas-do-mercado-livre, atualizada em 21/12/2026.
Fonte secundária: conferir na Central de Vendedores antes de anunciar.
"""
import math

FAIXAS = [(100, 1899), (1900, 4899), (4900, 7899), (7900, 9999),
          (10000, 11999), (12000, 14999), (15000, 19999), (20000, None)]
FRETE = [  # (peso máximo em kg, frete por faixa de preço)
    (0.3, (565, 685, 815, 1295, 1495, 1695, 1905, 2165)),
    (0.5, (595, 695, 825, 1385, 1615, 1815, 2045, 2325)),
    (1, (605, 715, 845, 1445, 1685, 1905, 2135, 2445)),
    (1.5, (615, 735, 865, 1475, 1715, 1945, 2175, 2545)),
    (2, (625, 745, 875, 1505, 1765, 1985, 2225, 2555)),
    (3, (635, 865, 915, 1645, 1915, 2165, 2435, 2705)),
    (4, (645, 875, 975, 1785, 2075, 2335, 2635, 2925)),
    (5, (655, 885, 1025, 1975, 2285, 2605, 2925, 3245)),
    (6, (665, 895, 1035, 2595, 2915, 3335, 3645, 4085)),
    (7, (675, 905, 1045, 2755, 3165, 3675, 4085, 4525)),
    (8, (685, 925, 1055, 2945, 3435, 3925, 4415, 4935)),
    (9, (695, 935, 1065, 3025, 3525, 4035, 4535, 5075)),
    (10, (705, 945, 1085, 3825, 4505, 5195, 5875, 6585)),
    (11, (705, 965, 1105, 4165, 4855, 5545, 6235, 6935)),
    (13, (715, 1005, 1145, 4255, 4975, 5685, 6385, 7095)),
    (15, (725, 1025, 1165, 4555, 5295, 6055, 6815, 7565)),
    (17, (735, 1045, 1185, 4895, 5655, 6405, 7135, 7935)),
    (20, (745, 1065, 1205, 5515, 6435, 7355, 8275, 9195)),
    (25, (765, 1105, 1225, 6455, 7575, 8545, 9625, 10685)),
    (30, (775, 1125, 1245, 6645, 7605, 8625, 9715, 10785)),
]


def frete(preco, peso):
    """Frete pago pelo vendedor. None se passar de 30 kg."""
    linha = next((v for limite, v in FRETE if peso <= limite), None)
    if linha is None:
        return None
    faixa = next(i for i, (_, fim) in enumerate(FAIXAS) if fim is None or preco <= fim)
    return linha[faixa]


def resultado(preco, custo, peso, cfg):
    """Quanto sobra vendendo a `preco`. custo já inclui a taxa do fornecedor."""
    f = frete(preco, peso)
    if f is None:
        return None
    comissao = math.ceil(preco * cfg["comissao"] / 100)
    imposto = math.ceil(preco * cfg["imposto"] / 100)
    lucro = preco - custo - f - comissao - imposto
    return dict(preco=preco, custo=custo, frete=f, comissao=comissao, imposto=imposto,
                lucro=lucro, margem=100 * lucro / preco)


def preco_minimo(custo, peso, cfg):
    """Menor preço que entrega a margem desejada (sobre o preço de venda)."""
    sobra = 1 - (cfg["comissao"] + cfg["imposto"] + cfg["margem"]) / 100
    if sobra <= 0:
        return None
    for inicio, fim in FAIXAS:
        f = frete(inicio, peso)
        if f is None:
            return None
        # +3 centavos cobrem os arredondamentos para cima de comissão e imposto
        p = max(inicio, math.ceil((custo + f + 3) / sobra))
        bonito = p // 100 * 100 + (90 if p % 100 <= 90 else 190)
        for tentativa in (bonito, p):  # terminar em ,90 quando não muda de faixa
            if fim is None or tentativa <= fim:
                return tentativa
    return None
