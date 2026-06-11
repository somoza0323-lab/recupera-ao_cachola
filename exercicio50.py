def somar(a, b):
    res = a + b
    print(f"Resultado da Soma: {res}")
    return res

def subtrair(a, b):
    res = a - b
    print(f"Resultado da Subtração: {res}")
    return res

def multiplicar(a, b):
    res = a * b
    print(f"Resultado da Multiplicação: {res}")
    return res

def dividir(a, b):
    res = 0.0
    if b != 0:
        res = a / b
        print(f"Resultado da Divisão: {res}")
    else:
        print("Resultado da Divisão: Erro (Divisão por zero)")
    return res

def inicio():
    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))
    
    print("\n--- Executando as 4 operações ---")
    s = somar(n1, n2)
    sSub = subtrair(n1, n2)
    m = multiplicar(n1, n2)
    d = dividir(n1, n2)
    
    soma_total = s + sSub + m + d
    print("\n-----------------------------------------")
    print(f"A soma de todos os retornos é: {soma_total}")

inicio()