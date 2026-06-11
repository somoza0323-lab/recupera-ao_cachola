# Inicializando matriz 2x2 com zeros
numeros = [[0, 0], [0, 0]]

for linha in range(2):
    for coluna in range(2):
        numeros[linha][coluna] = int(input(f"Digite o valor para [{linha}][{coluna}]: "))

print("\n--- Matriz Digitada ---")
for linha in range(2):
    for coluna in range(2):
        print(numeros[linha][coluna], end=" ")
    print()  # Pula linha