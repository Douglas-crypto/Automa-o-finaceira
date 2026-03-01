Diferenciais do Projeto
Ambiente Isolado: Utilização de venv para gerenciamento de dependências.

IA Real: Implementação do algoritmo RandomForestClassifier processando dados via Pandas.

Resiliência: Tratamento de exceções (try-except) em todas as camadas de entrada e persistência.

Qualidade: Suíte de testes unitários inclusa para validação de banco de dados.

Tecnologias Utilizadas
Python 3.13.

Pandas: Manipulação de dados do dataset.

Scikit-Learn: Treinamento e predição da IA.

SQLite3: Persistência de dados local.

Unittest: Garantia de integridade do sistema.

Como Executar o Projeto

1. Clone o repositório:

Bash
git clone https://github.com/Douglas-Crypto/Automa-o-finaceira.git
cd Automa-o-finaceira

2. Configure o Ambiente Virtual:

Bash
python3 -m venv venv
source venv/bin/activate

3. Instale as dependências:

Bash
pip install -r requirements.txt

4. Execute os Testes:

Bash
python3 test.py

5. Rode a aplicação:

Bash

python3 main.py
Estrutura de Arquivos

main.py: Fluxo principal, treinamento da IA e interface de terminal.

banco.py: Classe de gerenciamento do banco de dados SQLite.

test.py: Scripts de testes automatizados.

dados_treino.csv: Dataset utilizado para alimentar o conhecimento da IA.

requirements.txt: Lista de bibliotecas necessárias para o projeto.

Como a IA Funciona?

O modelo analisa o valor da transação e o tipo de pagamento (Débito/Crédito) e compara com os padrões aprendidos no arquivo dados_treino.csv. Através de uma "Floresta Aleatória" de decisões, o sistema identifica a categoria mais provável para o novo gasto inserido.