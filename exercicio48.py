import os

def inicio():
    # Matriz 2x9 representando as vagas vazias
    estacionamento = [["Vazio"] * 9 for _ in range(2)]
    
    while True:
        print("\n--- MENU ESTACIONAMENTO ---")
        print("1. Exibir vagas")
        print("2. Cadastrar veículo")
        print("3. Desocupar vaga (Buscar veículo)")
        print("4. Sair")
        opcao = int(input("Escolha uma opção: "))
        
        # Limpar console de forma compatível cross-platform
        os.system('cls' if os.name == 'nt' else 'clear')
        
        if opcao == 1:
            print("--- MAPA DE VAGAS ---")
            for linha in range(2):
                print(f"Lado {linha + 1}: ", end="")
                for coluna in range(9):
                    print(f"[{estacionamento[linha][coluna]}] ", end="")
                print()
                
        elif opcao == 2:
            linha = int(input("Digite o lado (1 ou 2): ")) - 1
            coluna = int(input("Digite a vaga (1 a 9): ")) - 1
            
            if 0 <= linha < 2 and 0 <= coluna < 9:
                if estacionamento[linha][coluna] == "Vazio":
                    placa = input("Digite a placa do veículo: ")
                    estacionamento[linha][coluna] = placa
                    print("Veículo cadastrado com sucesso!")
                else:
                    print("Erro: Esta vaga já está ocupada!")
            else:
                print("Vaga inválida!")
                
        elif opcao == 3:
            placa = input("Digite a placa do veículo para retirar: ")
            encontrado = False
            
            for linha in range(2):
                for coluna in range(9):
                    if estacionamento[linha][coluna] == placa:
                        estacionamento[linha][coluna] = "Vazio"
                        print(f"Veículo encontrado no Lado {linha + 1}, Vaga {coluna + 1} e liberado!")
                        encontrado = True
                        
            if not encontrado:
                print(f"Veículo com a placa {placa} não foi encontrado.")
                
        elif opcao == 4:
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!")

inicio()