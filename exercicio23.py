estacao = input("Digite a estação desejada (outono, inverno, primavera, verao): ").lower()

if estacao == "outono":
    print("O outono começa dia 20 de março.")
elif estacao == "inverno":
    print("O inverno começa dia 21 de junho.")
elif estacao == "primavera":
    print("A primavera começa dia 22 de setembro.")
elif estacao in ["verao", "verão"]:
    print("O verão começa dia 21 de dezembro.")
else:
    print("Estação não reconhecida.")