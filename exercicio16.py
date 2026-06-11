nome = input("Nome do aluno: ")
nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))

media = (nota1 + nota2) / 2

if media >= 6.0:
    print("APROVADO(A)")
elif media >= 5.0:
    print("EM RECUPERAÇÃO")
else:
    print("REPROVADO(A)")