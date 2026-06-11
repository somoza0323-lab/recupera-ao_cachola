numeros = [0] * 10

for i in range(10):
    numeros[i] = int(input(f"Digite o {i + 1}º número: "))

print("\n--- Números na Ordem Inversa ---")
for i in range(9, -1, -1):
    print(numeros[i], end=" ")
print()