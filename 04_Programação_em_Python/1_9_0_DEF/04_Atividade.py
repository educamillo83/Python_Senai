#verificar número 
def verificar_numero(numero):
    if numero % 2 == 0:
        return "O número é par."
    else:
        return "O número é ímpar."

num = int(input("Digite um número inteiro: "))
mensagem = verificar_numero(num)
print(mensagem)