def calcular_media_tres_notas(n1, n2, n3):
    return (n1 + n2 + n3) / 3

def inicio():
    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    nota3 = float(input("Nota 3: "))
    
    media = calcular_media_tres_notas(nota1, nota2, nota3)
    print(f"A média das três notas é: {media:.2f}")

inicio()