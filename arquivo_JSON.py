# Criando funções responsáveis por gravar e ler os dados do JSON

import json
from datetime import datetime

# Constante que define o arquivo onde as transações serão armazenadas
ARQUIVO_JSON = "transacoes.json"

# Função para ler e carregar os dados
def carregar_dados():
    try:
     with open(ARQUIVO_JSON, "r", encoding="utf-8") as f:
         return json.load(f)

    except(FileNotFoundError, json.JSONDecodeError):
        return [] # Se o arquivo não existir ou estiver vazio

# Função para salvar novas transações
def salvar_transacao(titular, tipo, valor):
        dados = carregar_dados()

        nova_transacao = {
            "titular": titular,
            "tipo": tipo,
            "valor": valor,
            "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        dados.append(nova_transacao)  # Adiciona a nova transação à lista
        # Salva todos os dados de volta no arquivo JSON
        with open(ARQUIVO_JSON, "w", encoding="utf-8") as f:
           json.dump(dados, f, indent = 4, ensure_ascii=False)

