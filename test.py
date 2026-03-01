import unittest
from banco import BancoDados

class TestFinanceiro(unittest.TestCase):
    def setUp(self):
        self.db = BancoDados("test.db")
        self.db.criar_tabela()

    def test_conexao_banco(self):
        conn = self.db.conectar()
        self.assertIsNotNone(conn)
        conn.close()

    def test_insert_try_catch(self):
        # Testa se o sistema não quebra ao tentar salvar dados
        try:
            self.db.salvar_predicao(10.0, 0, "Teste")
            sucesso = True
        except:
            sucesso = False
        self.assertTrue(sucesso)

if __name__ == "__main__":
    unittest.main()