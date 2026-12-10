#verificar estoque
def verificar_estoque(quantidade):
    if quantidade <= 5:
        return "Estoque crítico"
    elif quantidade <= 20:
        return "Estoque baixo"
    else:
        return "Estoque adequado"
produto = input("Digite o nome do produto: ")
qtd = int(input("Digite a quantidade disponível em estoque: "))

situacao = verificar_estoque(qtd)
print(f"Produto: {produto} | Situação: {situacao}")