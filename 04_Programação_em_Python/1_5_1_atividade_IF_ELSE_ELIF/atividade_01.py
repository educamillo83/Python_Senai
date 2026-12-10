try:
    idade = int(input(" Digite sua idade: ")) 
    if idade < 0:
        print("Idade Inválida")
    elif idade <= 12:
        print("Criança")
    elif idade <= 17:
        print("Adolescente")
    else:
         print("Adulto")  
except:
         print("Errou.Pro favor, digite apenas números")   
