import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import logging
from banco import BancoDados

class IAFinanceira:
    def __init__(self):
        self.modelo = RandomForestClassifier()
        self.db = BancoDados()
        self.db.criar_tabela()

    def treinar(self):
        try: # Note o recuo aqui
            # Agora lemos de um arquivo externo, como um sistema real
            df = pd.read_csv('dados_treino.csv')
            
            X = df[['valor', 'tipo']]
            y = df['categoria']
            
            self.modelo.fit(X, y)
            logging.info("IA treinada com base em dados reais (CSV).")
        except FileNotFoundError:
            logging.error("Erro: O arquivo dados_treino.csv não foi encontrado.")
        except Exception as e:
            logging.error(f"Falha no treinamento: {e}")

    def executar(self):
        try:
            print("\n--- Sistema de Classificação Financeira IA ---")
            valor = float(input("Digite o valor do gasto (ex: 45.50): "))
            tipo = int(input("Tipo (0 para Débito, 1 para Crédito): "))

            # Predição
            categoria = self.modelo.predict([[valor, tipo]])[0]
            print(f"\nA IA classificou este gasto como: {categoria}")

            # Salvar no Banco
            self.db.salvar_predicao(valor, tipo, categoria)
            print("Dados salvos com sucesso no banco de dados!")

        except ValueError:
            print("Erro: Por favor, insira valores numéricos válidos.")
        except Exception as e:
            logging.error(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    app = IAFinanceira()
    app.treinar()
    app.executar()