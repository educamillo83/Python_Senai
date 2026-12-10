def exibir_cadastro(nome, idade, peso):
    print("\n--- Dados Cadastrados ---")
    print(f"Nome completo: {nome}")
    print(f"Idade: {idade} anos")
    print(f"Peso: {peso:.1f} kg")
    print("-------------------------")

def iniciar_cadastro():
    while True:
        nome = input("Digite seu nome completo: ").strip()
        idade = int(input("Digite sua idade: "))
        peso = float(input("Digite seu peso (kg): "))

        exibir_cadastro(nome, idade, peso)

        if not deseja_continuar("realizar um novo cadastro"):
            break

if __name__ == "__main__":
    iniciar_cadastro()