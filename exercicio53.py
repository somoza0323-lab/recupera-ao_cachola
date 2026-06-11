def calcular_gratificacao(sal, m):
    percentual = 0.0
    if 1 <= m <= 5:
        percentual = 0.30
    elif 6 <= m <= 11:
        percentual = 0.40
    elif m == 12:
        percentual = 0.60
        
    gratificacao = sal * percentual
    print("\n--- RESULTADO DA SIMULAÇÃO ---")
    print(f"Percentual aplicado: {percentual * 100:.0f}%")
    print(f"Valor da Gratificação: R$ {gratificacao:.2f}")
    print(f"Salário Total: R$ {sal + gratificacao:.2f}")

def inicio():
    salario = float(input("Digite o salário básico do funcionário: R$ "))
    mes = int(input("Digite o número do mês que deseja simular (1 a 12): "))
    
    if 1 <= mes <= 12:
        calcular_gratificacao(salario, mes)
    else:
        print("Mês inválido!")

inicio()