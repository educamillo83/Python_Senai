soma = 0

for contador in range(1, 6):
    numero = int(input(f"Digite o {contador}º número inteiro: "))
    soma += numero

print(f"A soma de todos os números digitados é: {soma}")
