contador = 1
soma = 0.0

while contador <= 5:
    numero = float(input(f"Digite o {contador}º número: "))
    soma += numero
    contador += 1

print(f"\nA soma total dos números digitados é: {soma}")