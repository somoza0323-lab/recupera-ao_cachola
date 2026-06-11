def verificar_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False

def inicio():
    num = int(input("Digite um número para verificar se é par: "))
    
    eh_par = verificar_par(num)
    
    if eh_par:
        print(f"O número {num} é PAR.")
    else:
        print(f"O número {num} é ÍMPAR.")

inicio()