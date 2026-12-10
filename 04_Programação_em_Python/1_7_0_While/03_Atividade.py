opcao = 0
while opcao !=4:
    print("\n Menu ")
    print("1 - Cadastro")
    print("2 - Consulta ")
    print("3 - Relatório")
    print("4 - Sair")
    opcao = int(input("Escolha uma opção: "))
    if opcao == 1:
        print("Você acessou a opção: Cadastro ")
    elif opcao == 2:
        print("Você acessou a opção: Consulta")
    elif opcao == 3:
        print("Você acessou a opção: Relatório ")
    elif opcao == 4:
        print("Sair ")
    else:
        print("Opção Inválida.Tente novamente")    
