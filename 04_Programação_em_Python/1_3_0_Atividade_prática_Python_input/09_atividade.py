#Constante de gravitaçã universal (6.67 x 10⁻11)
G = 6.67e-11

#recebe as massas e a distância 
m1 = float(input("Digite a massa do primeiro corpo(em kg): "))
m2 = float(input("Digite a massa do segundo corpo(em kg): "))
d = float(input("Digite a distância entre os corpos(em metro): "))
#Calcula a força gravitacional
forca = G*((m1*m2) / (d**2))
print(f"A força gravitacional entre os dois corposé de {forca:.4e} N.")