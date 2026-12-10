#Amperagem do chuveiro
amperagem = float(input("Digite a amperagem: "))

#Calcula o disjuntor adequado
disjuntor = amperagem * 1.10

#Exibe o resultado
print(f"O disjuntor adequado para este chuveiro deve ser de {disjuntor}A")