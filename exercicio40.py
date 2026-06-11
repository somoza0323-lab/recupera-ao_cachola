lista = [0] * 6

for i in range(6):
    lista[i] = int(input(f"Digite um número inteiro para a posição {i}: "))

maior_valor = lista[0]

for i in range(1, 6):
    if lista[i] > maior_valor:
        maior_valor = lista[i]

print(f"\nO maior valor encontrado dentro do vetor é: {maior_valor}")