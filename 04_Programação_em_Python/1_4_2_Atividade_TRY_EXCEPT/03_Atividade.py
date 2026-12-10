try:
    preco = float(input("Digite o preço do produto(R$):"))
    desconto = float(input("Digite o percentual de desconto: "))
    if preco <0 or desconto <0 or desconto >100:
        print("O preço não pode ser negativo eo desconto deve ser entre 0 e 100% ")
    else:
        valor_desconto = preco * (desconto / 100)   
        preco_final = preco - valor_desconto
        print(f" Preço final com desconto: {preco_final:.2f}") 

except ValueError:   
    print("Digite apenas números") 