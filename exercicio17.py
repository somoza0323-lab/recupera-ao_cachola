quantidade = int(input("Digite a quantidade de sucos desejada: "))

if quantidade > 10:
    preco_final = quantidade * 4.50
else:
    preco_final = quantidade * 5.50

print(f"Preço final a ser pago: R$ {preco_final:.2f}")