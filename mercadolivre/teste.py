import unittest

import anuncio
import banco
import fornecedores
import taxas

CFG = banco.PADRAO


def item(**k):
    return {**dict(fornecedor="x", codigo="1", nome="Comedouro", descricao="", custo=3000, estoque=20,
                   peso=0.5, imagem="", link=""), **k}


class Taxas(unittest.TestCase):
    def test_minimo_sempre_da_a_margem_e_e_o_menor(self):
        for custo in list(range(200, 40000, 137)):
            for peso in (0.2, 1, 6, 29):
                p = taxas.preco_minimo(custo, peso, CFG)
                self.assertGreaterEqual(taxas.resultado(p, custo, peso, CFG)["margem"], 20)
                # um real e pouco abaixo já não pode dar a margem (salvo troca de faixa)
                r = taxas.resultado(max(100, p - 110), custo, peso, CFG)
                self.assertLess(r["margem"], 20)

    def test_faixa_e_limites(self):
        self.assertEqual(taxas.frete(7899, 0.5), 825)
        self.assertEqual(taxas.frete(7900, 0.5), 1385)
        self.assertIsNone(taxas.preco_minimo(1000, 31, CFG))


class Fluxo(unittest.TestCase):
    def setUp(self):
        self.db = banco.abrir(":memory:")
        banco.salvar_produtos(self.db, [item()])

    def test_veredito(self):
        p = dict(banco.produto(self.db, 1))
        self.assertEqual(banco.analisar(p, CFG)["status"], "falta_mercado")
        self.assertEqual(banco.analisar({**p, "preco_mercado": 9000}, CFG)["status"], "bom")
        self.assertEqual(banco.analisar({**p, "preco_mercado": 4000}, CFG)["status"], "caro")

    def test_nao_aprova_abaixo_da_margem(self):
        with self.assertRaises(ValueError):
            banco.aprovar(self.db, 1, 4000, "t", "")

    def test_alerta_quando_custo_sobe_sem_perder_aprovacao(self):
        banco.aprovar(self.db, 1, 7000, "t", "")
        banco.salvar_produtos(self.db, [item(custo=5000)])
        p = banco.analisar(banco.produto(self.db, 1), CFG)
        self.assertTrue(p["aprovado"])
        self.assertIn("margem", p["alerta"])

    def test_venda_duplicada_e_etapas(self):
        banco.nova_venda(self.db, 1, 1, 7000, "ML1")
        with self.assertRaises(ValueError):
            banco.nova_venda(self.db, 1, 1, 7000, "ML1")
        banco.avancar(self.db, 1)
        with self.assertRaises(ValueError):
            banco.avancar(self.db, 1)  # sem número do pedido no fornecedor
        banco.avancar(self.db, 1, "F9")
        with self.assertRaises(ValueError):
            banco.cancelar(self.db, 1)

    def test_bloqueia_prejuizo_e_falta_de_estoque(self):
        banco.nova_venda(self.db, 1, 1, 7000, "ML1")
        banco.nova_venda(self.db, 1, 50, 7000, "ML2")
        banco.salvar_produtos(self.db, [item(custo=6500)])
        for v in (1, 2):
            with self.assertRaises(ValueError):
                banco.avancar(self.db, v)

    def test_taxa_do_fornecedor(self):
        self.assertEqual(banco.custo_total(item(fornecedor="calcados", custo=1000)), 1100)


class Textos(unittest.TestCase):
    def test_titulo(self):
        t = anuncio.titulo("Guia Retrátil Elo Imports Pro 3m Para Cães Até 10kg Azul Para Cães Pequenos E Médios")
        self.assertLessEqual(len(t), 60)
        self.assertEqual(t.count("Cães"), 1)

    def test_descricao_sem_contato(self):
        self.assertNotIn("www", anuncio.descricao(item(descricao="Bom\nVeja www.loja.com")))

    def test_csv(self):
        p = fornecedores.ler_csv("\ufeffcodigo;nome;custo;estoque;peso\n7;Bota;R$ 1.089,90;12;0,8\n", "calcados")
        self.assertEqual((p[0]["custo"], p[0]["peso"]), (108990, 0.8))
        with self.assertRaises(ValueError):
            fornecedores.ler_csv("nome,custo\na,1\n", "x")


if __name__ == "__main__":
    unittest.main()
