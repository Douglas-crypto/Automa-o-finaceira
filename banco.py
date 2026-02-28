import sqlite3
import logging

# Configura logs para rastrear erros profissionalmente
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

class BancoDados:
    def __init__(self, nome_banco="financeiro.db"):
        self.nome_banco = nome_banco

    def conectar(self):
        """Tenta estabelecer conexão com SQLite usando try-except."""
        try:
            return sqlite3.connect(self.nome_banco)
        except sqlite3.Error as e:
            logging.error(f"Erro ao conectar ao banco: {e}")
            return None

    def criar_tabela(self):
        query = """
        CREATE TABLE IF NOT EXISTS transacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            valor REAL NOT NULL,
            tipo_pagamento INTEGER NOT NULL,
            categoria TEXT NOT NULL
        );
        """
        try:
            with self.conectar() as conn:
                if conn:
                    conn.execute(query)
                    logging.info("Banco de dados pronto para uso.")
        except Exception as e:
            logging.error(f"Erro na criação da tabela: {e}")

    def salvar_predicao(self, valor, tipo, categoria):
        try:
            with self.conectar() as conn:
                if conn:
                    cursor = conn.cursor()
                    cursor.execute(
                        "INSERT INTO transacoes (valor, tipo_pagamento, categoria) VALUES (?, ?, ?)",
                        (valor, tipo, categoria)
                    )
                    conn.commit()
        except Exception as e:
            logging.error(f"Falha ao salvar transação: {e}")