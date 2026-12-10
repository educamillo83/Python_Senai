#calcular média
def calcular_media(nota1, nota2, nota3):
    media = (nota1 + nota2 + nota3) / 3
    return media

# Programa principal
n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))

media_final = calcular_media(n1, n2, n3)

print(f"Média: {media_final:.2f}")
if media_final <= 4.0:
    print("Situação: Reprovado")
elif media_final <7.0:
    print("Situação: Recuperação")   
else:
    print("Situação: Aprovado")