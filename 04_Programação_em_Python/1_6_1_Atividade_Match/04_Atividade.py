valor = float(input("Digite o valor do produto"))
print("Categorias: ")
print("1 - Informática (10%)")
print("2 - Eletrônicos (5%)")
print("Acessórios (2%)")
categoria = int(input("Escolha a categoria:"))
match categoria:
    case 1 :
        valor_final = valor * 0.90
        print(f"O desconto foi de 10%.Valor final R$:{valor_final:.2f}")
    case 2 :
        valor_final = valor * 0.95
        print(f"O desconto foi de 5%.Valor final R$:{valor_final:.2f}")
    case 3 :
        valor_final = valor * 0.98
        print(f"O desconto foi de 2%.Valor final R$:{valor_final:.2f}")  
    case _:
        print("Categoria inválida")          
