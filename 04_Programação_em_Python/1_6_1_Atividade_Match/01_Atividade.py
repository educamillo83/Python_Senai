num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
operacao = input("Escola a operação(+,-,*,/)")
match operacao:
    case "+":
        print(f"Resultado:{num1 + num2}")
    case "-":
        print(f"Resultado:{num1 - num2}")
    case "*":
        print(f"Resultado:{num1 * num2}")
    case "/":
        if num2 !=0:
          print(f"Resultado:{num1 / num2}")            
        else:
          print("ERRO: Não é possivel dividir por 0")
    case _:
        print("Operação inválida")