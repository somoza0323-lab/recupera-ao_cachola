import os

def exibir_menu_xpto():
    print("\n===============================")
    print("        XPTO BIKES            ")
    print("===============================")
    print("1. Ver Bicicletas")
    print("2. Agendar Oficina")
    print("3. Sair")
    print("Escolha uma opção: ", end="")

def inicio():
    while True:
        exibir_menu_xpto()
        opcao = int(input())
        
        os.system('cls' if os.name == 'nt' else 'clear')
        if opcao == 1:
            print("Acessando área de Vendas...\n")
        elif opcao == 2:
            print("Acessando área de Manutenção...\n")
        elif opcao == 3:
            break

inicio()