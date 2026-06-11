def frete_3_dias_ref(valor):
    return valor + 25.00

def frete_5_dias_ref(valor):
    return valor + 20.00

def frete_7_dias_ref(valor):
    return valor + 15.00

def frete_10_dias_ref(valor):
    return valor + 10.00

def inicio():
    valor_cliente = float(input("Digite o valor total da compra: R$ "))
    print("\nEscolha o prazo de entrega:")
    print("1 - 3 dias úteis (+ R$ 25,00)")
    print("2 - 5 dias úteis (+ R$ 20,00)")
    print("3 - 7 dias úteis (+ R$ 15,00)")
    print("4 - 10 dias úteis (+ R$ 10,00)")
    opcao = int(input("Opção: "))
    
    if opcao == 1: valor_cliente = frete_3_dias_ref(valor_cliente)
    elif opcao == 2: valor_cliente = frete_5_dias_ref(valor_cliente)
    elif opcao == 3: valor_cliente = frete_7_dias_ref(valor_cliente)
    elif opcao == 4: valor_cliente = frete_10_dias_ref(valor_cliente)
    else: print("Opção de entrega inválida!")
        
    print(f"Valor atualizado na variável principal: R$ {valor_cliente:.2f}")

inicio()