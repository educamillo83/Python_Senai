#Senha de acesso:
senha_correta = 12345
senha = int(input("Digite a senha: "))

while senha != senha_correta:
    print("Senha incorreta! Tente novamente.")
    senha = int(input("Digite a senha: "))

print("Acesso autorizado!")