def reajuste_gasolina(gasolina, etanol):
    return gasolina + (etanol * 0.27)

def reajuste_etanol(etanol):
    return etanol + (etanol * 0.27)

def inicio():
    preco_gasolina = float(input("Digite o preço atual da Gasolina: R$ "))
    preco_etanol = float(input("Digite o preço atual do Etanol: R$ "))
    
    opcao = input("\nQual combustível deseja reajustar? (G - Gasolina / E - Etanol / A - Ambos): ").upper()
    
    if opcao == 'G':
        preco_gasolina = reajuste_gasolina(preco_gasolina, preco_etanol)
    elif opcao == 'E':
        preco_etanol = reajuste_etanol(preco_etanol)
    elif opcao == 'A':
        preco_gasolina = reajuste_gasolina(preco_gasolina, preco_etanol)
        preco_etanol = reajuste_etanol(preco_etanol)
    else:
        print("Opção inválida!")
        
    print("\n--- VALORES FINAIS NO POSTO ---")
    print(f"Gasolina: R$ {preco_gasolina:.2f}")
    print(f"Etanol: R$ {preco_etanol:.2f}")

inicio()