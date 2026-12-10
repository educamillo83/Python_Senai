#jogo da adivinhação:
numero_secreto = 25
tentativas = 0
palpite = 0

while palpite != numero_secreto:
    palpite = int(input("Adivinhe o número secreto: "))
    tentativas += 1
    
    if palpite > numero_secreto:
        print("O número secreto é menor!")
    elif palpite < numero_secreto:
        print("O número secreto é maior!")

print("Parabéns! Você acertou!")
print(f"Total de tentativas: {tentativas}")