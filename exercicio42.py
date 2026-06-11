matriz = [[0.0]*3 for _ in range(3)]
soma = 0.0

for l in range(3):
    for c in range(3):
        matriz[l][c] = float(input(f"Digite o número real para [{l}][{c}]: "))
        soma += matriz[l][c]

print(f"\nA soma de todos os elementos da matriz é: {soma}")