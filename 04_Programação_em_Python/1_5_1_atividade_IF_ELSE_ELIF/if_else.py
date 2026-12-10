nome = input("Digite seu nome: ")
print(f"Seu nome é: {nome}")
try:
    idade = int(input("Digite sua idade: "))
    print(f"Sua idade é: {idade}")
    if idade > 20:
       print("Vocé é velho")
    else:
       print("Você ta novo")
except ValueError:
    print("Erro, Digite apenas numeros")  
try:
    nome_rua = str(input(f"Nome da rua é: ")) 
    print(f"O nome da rua é: {nome_rua}")   
except ValueError:
    print("Não digite numeros")    
try:
     numero_casa = int(input("Digite o numero da casa: "))
     print(f"Numero da casa  é: {numero_casa} ")
except ValueError:
    print("Digite apenas números") 
