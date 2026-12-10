saldo = 1000.00
print("Menu Bancário")
print("1 - Consultar Saldo")
print("2 - Depositar")
print("3 - Sacar")
print("4 - Sair")
opcao = int(input("Escolha uma opção: "))
match opcao:
    case 1:
        print(f"Seu saldo atual é R$: {saldo:.2f}")
    case 2:
        deposito = float(input("Digite o valor do depósito R$: "))  
        if deposito > 0:
            saldo += deposito
            print(f"Depósito realizado! Novo saldo R$: {saldo:.2f}")  
        else:
            print("Valor de depósito inválido")    
    case 3:
        saque = float(input("Digite ovalor para sacar R$: "))
        if 0 < saque <= saldo:
            saldo -= saldo
            print(f"Saque realizado!Novo saldo R$: {saldo:2f}")       
        else:
            print("Saldo insuficiente")    
    case 4:
        print("Saindo do sistema.Até breve")  
    case _:
        print("Opcão inválida")          
