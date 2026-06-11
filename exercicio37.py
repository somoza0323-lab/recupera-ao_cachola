nomes = [""] * 5  # Cria uma lista/vetor de tamanho 5

for i in range(5):
    nomes[i] = input(f"Digite o nome para a posição [{i}]: ")

print("\n--- Nomes Armazenados no Vetor ---")
for i in range(5):
    print(f"Posição {i}: {nomes[i]}")