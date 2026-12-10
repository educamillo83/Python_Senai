try:
    nome = str(input("Digite seu nome: "))
except:
    print("Opção inválida")  
try:
    idade = int(input("Digite sua idade: "))
    print(f"Nome: {nome}, idade: {idade}")
except:
    print("OPÇÃO INVÁLIDA, DIGITE APENAS NÚMEROS")          