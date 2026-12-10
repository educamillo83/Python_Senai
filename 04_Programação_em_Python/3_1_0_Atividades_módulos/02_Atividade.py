def deseja_continuar(acao="realizar uma nova operação"):
    while True:
        opcao = input(f"\nDeseja {acao}? (S para Sim / N para Finalizar): ").strip().upper()
        if opcao == "S":
            return True
        elif opcao == "N":
            print("Programa finalizado. Até logo!")
            return False
        else:
            print("Opção inválida. Digite apenas S ou N.")

import math
from utilidades import deseja_continuar

def calcular_circunferencia(raio):
    return 2 * math.pi * raio

# Observação: caso a equipe tenha a circunferência (C) e precise descobrir o raio (r),
# a fórmula inversa seria: r = circunferencia / (2 * math.pi)

def iniciar_calculo():
    while True:
        raio = float(input("Informe o raio da tubulação/circunferência (r): "))
        circunferencia = calcular_circunferencia(raio)

        print(f"Comprimento da circunferência (C): {circunferencia:.2f}")

        if not deseja_continuar("realizar um novo cálculo"):
            break

if __name__ == "__main__":
    iniciar_calculo()

    import math
from utilidades import deseja_continuar

def calcular_circunferencia(raio):
    return 2 * math.pi * raio

# Observação: caso a equipe tenha a circunferência (C) e precise descobrir o raio (r),
# a fórmula inversa seria: r = circunferencia / (2 * math.pi)

def iniciar_calculo():
    while True:
        raio = float(input("Informe o raio da tubulação/circunferência (r): "))
        circunferencia = calcular_circunferencia(raio)

        print(f"Comprimento da circunferência (C): {circunferencia:.2f}")

        if not deseja_continuar("realizar um novo cálculo"):
            break

if __name__ == "__main__":
    iniciar_calculo()

    from utilidades import deseja_continuar

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: não é possível dividir por zero."
    return a / b

def executar_calculadora():
    while True:
        print("\n=== Calculadora ===")
        print("1 - Soma")
        print("2 - Subtração")
        print("3 - Multiplicação")
        print("4 - Divisão")

        escolha = input("Escolha a operação (1/2/3/4): ").strip()
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if escolha == "1":
            print(f"Resultado: {somar(num1, num2):g}")
        elif escolha == "2":
            print(f"Resultado: {subtrair(num1, num2):g}")
        elif escolha == "3":
            print(f"Resultado: {multiplicar(num1, num2):g}")
        elif escolha == "4":
            resultado = dividir(num1, num2)
            print(f"Resultado: {resultado}")
        else:
            print("Operação inválida.")

        if not deseja_continuar("fazer outro cálculo"):
            break

if __name__ == "__main__":
    executar_calculadora()

    from utilidades import deseja_continuar

def calcular_imc(peso, altura):
    return peso / (altura ** 2)

def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25.0:
        return "Peso normal"
    elif imc < 30.0:
        return "Sobrepeso"
    elif imc < 35.0:
        return "Obesidade Grau I"
    elif imc < 40.0:
        return "Obesidade Grau II"
    else:
        return "Obesidade Grau III"

def iniciar_atendimento():
    while True:
        print("\n=== Cálculo de IMC Offline ===")
        peso = float(input("Digite o peso do paciente (kg): "))
        altura = float(input("Digite a altura do paciente (m): "))

        imc = calcular_imc(peso, altura)
        situacao = classificar_imc(imc)

        print(f"IMC calculado: {imc:.2f} kg/m²")
        print(f"Classificação: {situacao}")

        if not deseja_continuar("calcular o IMC de outro paciente"):
            break

if __name__ == "__main__":
    iniciar_atendimento()

