valores = [0.0] * 4
soma = 0.0

for i in range(4):
    valores[i] = float(input(f"Digite o valor real para o índice {i}: "))
    soma += valores[i]

print(f"\nA soma de todos os elementos informados é: {soma}")