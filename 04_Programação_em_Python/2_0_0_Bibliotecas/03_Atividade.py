from datetime import date

ano = int(input("Digite o ano de nascimento (AAAA): "))
mes = int(input("Digite o mês de nascimento (MM): "))
dia = int(input("Digite o dia de nascimento (DD): "))

hoje = date.today()
idade = hoje.year - ano

if (hoje.month, hoje.day) < (mes, dia):
    idade -= 1

print(f"Data atual: {hoje.strftime('%d/%m/%Y')}")
print(f"Resultado: {idade} anos.")