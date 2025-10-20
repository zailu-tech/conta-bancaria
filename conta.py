# Importar a função que registra transações no JSON
from arquivo_JSON import salvar_transacao

class ContaBancaria:
    # Inicializa a conta com titular e saldo inicial
    def __init__(self, titular, saldo_inicial = 0):
        self.titular = titular
        self.saldo = saldo_inicial

# Método para realizar depósito

    def depositar(self, valor):
        self.saldo += valor
        salvar_transacao (self.titular, "Depósito", valor) # registra a transação
        print(f"Depósito de R${valor:.2f} realizado com sucesso!")

# Método para realizar saque

    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente")
        else:
            self.saldo -= valor
            salvar_transacao(self.titular, "Saque", valor) # registra a transação
            print(f"Saque de R${valor:.2f} realizado com sucesso!")

# Método para realizar a exibição do saldo

    def exibir_saldo(self):
        print(f"Saldo atual de {self.titular}: R${self.saldo:.2f}")
