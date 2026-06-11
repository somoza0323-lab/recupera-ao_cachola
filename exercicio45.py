def somar_dois_numeros(a, b):
    resultado = a + b
    return resultado

def inicio():
    x = int(input("Digite o primeiro número: "))
    y = int(input("Digite o segundo número: "))
    
    soma = somar_dois_numeros(x, y)
    print(f"\nA soma calculada pela função é: {soma}")

inicio()