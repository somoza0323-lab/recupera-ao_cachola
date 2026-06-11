numero = int(input("Digite um número inteiro positivo: "))
fatorial = 1

for i in range(numero, 0, -1):
    fatorial *= i

print(f"O fatorial de {numero} ({numero}!) é: {fatorial}")