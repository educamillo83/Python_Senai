#calcular desconto 
def calcular_desconto(preco, percentual):
    valor_desconto = preco * (percentual / 100)
    preco_final = preco - valor_desconto
    return valor_desconto, preco_final

preco_produto = float(input("Digite o preço do produto: R$ "))
desconto_percentual = float(input("Digite o percentual de desconto (%): "))

desconto, final = calcular_desconto(preco_produto, desconto_percentual)

print(f"Preço original: R$ {preco_produto:.2f}")
print(f"Desconto aplicado: R$ {desconto:.2f}")
print(f"Preço final: R$ {final:.2f}")
