try:
    nota = float(input("Digite a nota do aluno: "))
    if   nota < 0 or nota > 10:
       print("Nota Inválida")
    elif nota <5:
       print("Reprovado.")
    elif nota <7:
       print("Recuperação")
        
    else:
       print("Aprovado.")

except:
       print("Inválido.")    
