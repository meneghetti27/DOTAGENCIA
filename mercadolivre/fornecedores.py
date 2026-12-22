"""Leitura dos catálogos. Cada produto vira um dict com valores em centavos."""
import csv
import html
import io
import json
import re

def _num(v):
    try:
        return max(0.0, float(str(v or 0).replace(",", ".")))
    except ValueError:
        return 0.0


def _texto(t):
    t = re.sub(r"(?i)<br\s*/?>|</(p|li|h\d|div)>", "\n", t or "")
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return "\n".join(l for l in (re.sub(r"\s+", " ", x).strip() for x in t.split("\n")) if l)


def _woo(p, fornecedor):
    d = p.get("dimensions") or {}
    volume = _num(d.get("length")) * _num(d.get("width")) * _num(d.get("height"))
    peso = _num(p.get("weight"))
    # A loja não publica o estoque; usamos o máximo que o carrinho aceita.
    # 9999 = sem controle de quantidade, então não serve como prova de estoque.
    maximo = int((p.get("add_to_cart") or {}).get("maximum") or 0)
    estoque = maximo if p.get("is_in_stock") and maximo < 9999 else 0
    casas = int(p["prices"].get("currency_minor_unit", 2))
    return dict(fornecedor=fornecedor, codigo=str(p["id"]), nome=_texto(p["name"]),
                descricao=_texto(p.get("description") or p.get("short_description")),
                custo=round(int(p["prices"]["price"]) * 10 ** (2 - casas)),
                estoque=estoque, peso=max(peso, volume / 6000) or 1.0,
                imagem=(p.get("images") or [{}])[0].get("src", ""),
                link=p.get("permalink", ""))


def ler_woocommerce(texto, fornecedor):
    """Lista de produtos em JSON no formato da loja WooCommerce (Store API)."""
    lista = [_woo(p, fornecedor) for p in json.loads(texto)
             if p.get("type") == "simple" and p.get("prices")]
    return [p for p in lista if p["custo"] > 0]


def dinheiro(texto):
    """'1.234,56', '1234.56' ou 'R$ 20' -> centavos."""
    t = re.sub(r"[^\d,.]", "", str(texto or ""))
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    return round(float(t) * 100) if t else 0


def ler_csv(texto, fornecedor):
    """Colunas: codigo, nome, custo, estoque, peso (kg), descricao, imagem, link."""
    texto = texto.lstrip("\ufeff")
    sep = ";" if texto.split("\n", 1)[0].count(";") else ","
    leitor = csv.DictReader(io.StringIO(texto), delimiter=sep)
    faltam = {"codigo", "nome", "custo", "estoque"} - set(leitor.fieldnames or [])
    if faltam:
        raise ValueError("Faltam colunas na planilha: " + ", ".join(sorted(faltam)))
    saida = []
    for i, l in enumerate(leitor, 2):
        try:
            custo, estoque = dinheiro(l["custo"]), int(l["estoque"] or 0)
        except (ValueError, TypeError):
            raise ValueError(f"Linha {i}: custo ou estoque inválido") from None
        if not l["codigo"] or not l["nome"] or custo <= 0:
            raise ValueError(f"Linha {i}: código, nome e custo são obrigatórios")
        saida.append(dict(fornecedor=fornecedor, codigo=l["codigo"], nome=l["nome"], custo=custo,
                          estoque=estoque, peso=_num(l.get("peso")) or 1.0,
                          descricao=l.get("descricao") or "", imagem=l.get("imagem") or "",
                          link=l.get("link") or ""))
    return saida
