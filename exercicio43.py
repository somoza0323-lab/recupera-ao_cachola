tabela = [[0]*4 for _ in range(4)]

for l in range(4):
    for c in range(4):
        tabela[l][c] = int(input(f"Digite para [{l}][{c}]: "))

print("\n--- Elementos da Diagonal Principal ---")
for l in range(4):
    print(tabela[l][l], end=" ")
print()