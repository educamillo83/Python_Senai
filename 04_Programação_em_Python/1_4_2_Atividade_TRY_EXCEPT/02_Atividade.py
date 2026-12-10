try:
    numero1 = int(input("Digite o primeiro número: "))
except:
    print("Digite apenas números")    
try:
    numero2 = int(input("Digite o segundo número: "))
except:
    print("Digite apenas números")  
try:
    resultado = numero1 + numero2
    print(f"O resultado da soma de:{numero1} + {numero2} é = {resultado} ")  
except:
    print("Digite apenas números")         