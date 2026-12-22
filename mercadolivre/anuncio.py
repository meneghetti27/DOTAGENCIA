"""Rascunho do anúncio: título de até 60 caracteres e descrição organizada."""
import re

# Produtos que costumam exigir registro/autorização ou dar problema: revisar à mão.
RISCO = re.compile(r"\b(suplement\w*|rem[eé]dio\w*|medicament\w*|ado[cç]ante\w*|stevia|psyllium|"
                   r"sucralose|vitamina\w*|cosm[eé]tic\w*|perfume\w*|veneno|inseticida\w*|"
                   r"faca\w*|canivete\w*|arma\w*|laser|cigarro\w*|vape\w*|bateria\w*|alimento\w*|"
                   r"comprimido\w*|vinagre|a[cç][uú]car|quinoa|chia|desinfetante\w*)\b", re.I)
MINUSCULAS = {"de", "da", "do", "das", "dos", "e", "em", "para", "com", "sem", "a", "o"}


def risco(nome):
    achou = RISCO.search(nome)
    return achou.group(0) if achou else ""


def titulo(nome, limite=60):
    nome = re.sub(r"\bc/\s*", "com ", nome, flags=re.I)
    nome = re.sub(r"\s*[–—|]\s*|\s+-\s+", " ", nome)
    palavras, vistas = [], set()
    for p in nome.split():
        chave = p.lower()
        if chave in vistas and chave not in MINUSCULAS:
            continue
        vistas.add(chave)
        nova = chave if chave in MINUSCULAS and palavras else p[:1].upper() + p[1:]
        if len(" ".join(palavras + [nova])) > limite:
            break
        palavras.append(nova)
    while len(palavras) > 1 and palavras[-1].lower() in MINUSCULAS:
        palavras.pop()
    return " ".join(palavras)[:limite]


def descricao(p):
    # Telefone, e-mail e link na descrição são proibidos no Mercado Livre.
    corpo = [l for l in p["descricao"].split("\n")
             if not re.search(r"https?://|www\.|@|whats|\(\d\d\)\s*\d", l, re.I)]
    partes = [titulo(p["nome"], 200), "", "SOBRE O PRODUTO"] + (corpo or ["(completar)"])
    partes += ["", "COMPRA SEGURA", "Produto novo.",
               "Ficou com dúvida? Mande sua pergunta aqui no anúncio."]
    return "\n".join(partes)
