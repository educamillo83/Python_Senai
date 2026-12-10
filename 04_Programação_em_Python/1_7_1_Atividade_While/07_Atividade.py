#Caixa eletrônico:
saldo = 1000.00
opcao = 0

while opcao != 4:
    print("\n=== CAIXA ELETRÔNICO ===")
    print("1. Consultar saldo")
    print("2. Depositar dinheiro")
    print("3. Sacar dinheiro")
    print("4. Sair")
    
    opcao = int(input("Escolha uma opção: "))
    
    if opcao == 1:
        print(f"Saldo atual: R$ {saldo:.2f}")
    elif opcao == 2:
        deposito = float(input("Digite o valor para depósito: R$ "))
        if deposito > 0:
            saldo += deposito
            print(f"Depósito realizado! Novo saldo: R$ {saldo:.2f}")
        else:
            print("Valor inválido para depósito.")
    elif opcao == 3:
        saque = float(input("Digite o valor para saque: R$ "))
        if saque > saldo:
            print("Saldo insuficiente!")
        elif saque <= 0:
            print("Valor inválido para saque.")
        else:
            saldo -= saque
            print(f"Saque realizado! Novo saldo: R$ {saldo:.2f}")
    elif opcao == 4:
        print("Encerrando o atendimento. Obrigado!")
    else:
        print("Opção inválida! Escolha de 1 a 4.")