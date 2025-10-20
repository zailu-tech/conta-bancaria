from conta import ContaBancaria  # Importa a classe que define as operações da conta

# Solicita o nome do titular da conta e cria uma instância de ContaBancaria
nome = input("Digite o nome do titular da conta: ")
conta = ContaBancaria(nome)

# Loop principal do programa — exibe o menu de opções até o usuário sair
while True:

    print("\n=== MENU PRINCIPAL ===")
    print("1 - Depositar ")
    print("2 - Sacar")
    print("3 - Ver saldo")
    print("4 - Sair")

    #Pede a escolha do usuário
    opcao = input("Escolha uma opção: ")

    # Opção 1: Depósito
    if opcao == "1":
        valor = float(input("Valor do deposito: R$"))
        conta.depositar(valor)

        # Opção 2: sacar
    elif opcao == "2":
        valor = float(input("Valor do saque: R$ "))
        conta.sacar(valor)

        # Opção 3: Ver saldo
    elif opcao == "3":
        conta.exibir_saldo()

        # Opção 4: Sair do programa
    elif opcao == "4":
        print("Encerrando...")
        break

        # Caso o usuário digite uma opção inválida
    else:
        print("Opcao invalida!")
print("Obrigado por usar o sistema da Conta Bancária! ")