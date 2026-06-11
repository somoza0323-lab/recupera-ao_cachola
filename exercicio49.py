def eh_vogal(l):
    if l in ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']:
        return True
    else:
        return False

def inicio():
    letra = input("Digite uma letra: ")
    resultado = eh_vogal(letra)
    
    if resultado:
        print(f"A letra '{letra}' é uma VOGAL.")
    else:
        print(f"A letra '{letra}' NÃO é uma vogal.")

inicio()