preco_etanol = float(input("Preço do litro do Etanol: R$ "))
preco_gasolina = float(input("Preço do litro da Gasolina: R$ "))

relacao = preco_etanol / preco_gasolina

if relacao < 0.7:
    print("Compensa abastecer com etanol.")
else:
    print("Compensa abastecer com gasolina.")