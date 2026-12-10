 #médias de notas:
soma = 0
quantidade = 0

nota = float(input("Digite uma nota (ou -1 para encerrar): "))

while nota != -1:
    soma += nota
    quantidade += 1
    nota = float(input("Digite uma nota (ou -1 para encerrar): "))

if quantidade > 0:
    media = soma / quantidade
    print(f"Quantidade de notas: {quantidade}")
    print(f"Média aritmética: {media:.2f}")
else:
    print("Nenhuma nota foi informada.")