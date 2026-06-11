prioridade = input("Você precisa de atendimento prioritário? (sim/nao): ").lower()

if prioridade == "sim":
    print("Vá para os caixas 1, 2 e 3.")
else:
    print("Vá para qualquer caixa, exceto os 1, 2 e 3, que são prioritários.")