def frete_3_dias(valor):
    print(f"Total com frete (3 dias): R$ {valor + 25.00:.2f}")

def frete_5_dias(valor):
    print(f"Total com frete (5 dias): R$ {valor + 20.00:.2f}")

def frete_7_dias(valor):
    print(f"Total com frete (7 dias): R$ {valor + 15.00:.2f}")

def frete_10_dias(valor):
    print(f"Total com frete (10 dias): R$ {valor + 10.00:.2f}")

def inicio():
    valor_cliente = float(input("Digite o valor total da compra: R$ "))
    print("\nEscolha o prazo de entrega:")
    print("1 - 3 dias úteis (+ R$ 25,00)")
    print("2 - 5 dias úteis (+ R$ 20,00)")
    print("3 - 7 dias úteis (+ R$ 15,00)")
    print("4 - 10 dias úteis (+ R$ 10,00)")
    opcao = int(input("Opção: "))
    
    if opcao == 1: frete_3_dias(valor_cliente)
    elif opcao == 2: frete_5_dias(valor_cliente)
    elif opcao == 3: frete_7_dias(valor_cliente)
    elif opcao == 4: frete_10_dias(valor_cliente)
    else: print("Opção de entrega inválida!")

inicio()