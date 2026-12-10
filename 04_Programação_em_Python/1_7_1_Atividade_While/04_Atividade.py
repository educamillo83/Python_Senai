#Soma de números:
contador = 1
soma = 0

while contador <= 5:
    numero = int(input(f"Digite o {contador}º número inteiro: "))
    soma += numero
    contador += 1
    print(f"A soma total dos números informados é: {soma}")