print("Suporte Técnico")
print("1 - Computador não liga")
print("2 - Computador lento")
print("3 - Problemas de internet")
print("4 - Problemas de impressão")

problema = int(input("Informe o número do problema"))
match problema:
    case 1 :
        print("Orientação:Verifique se o cabo de força está bem conctado na tomada e se a fonte está ligada ")
    case 2 :
        print("Orientação:Feche programas em segundo plano e reinicie o computador ")
    case 3 :
        print("Orientação:Reinicie o roteador/modem  ")
    case 4 :
        print("Orientação: Verifique se há papel e tinta e verifique a fila de impressão") 
    case _:
        print("Opção Inválida.Escolha uma opção de 1 a 4 ")               
