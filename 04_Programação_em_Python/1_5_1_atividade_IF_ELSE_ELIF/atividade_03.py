valor = float(input("Digite o valor da compra: "))
if valor <0:
    print("Compra inválida")
elif valor <= 100:
    print(f"Sem desconto.Valor final:R$:{valor:.2f}")
elif valor<=500:
    valor_final = valor * 0.90
    print(f"Desconto de 10%.Valor final.R${valor_final:.2f} ")
else:
    valor_final = valor * 0.85
    print(f"Desconto de 15%.Valor final: {valor_final:.2f}")