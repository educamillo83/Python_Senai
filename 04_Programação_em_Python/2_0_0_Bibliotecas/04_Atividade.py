from datetime import date, timedelta

hoje = date.today()
prazo = int(input("Prazo de entrega (em dias): "))

previsao = hoje + timedelta(days=prazo)

print(f"Data do pedido: {hoje.strftime('%d/%m/%Y')}")
print(f"Previsão de entrega: {previsao.strftime('%d/%m/%Y')}.")