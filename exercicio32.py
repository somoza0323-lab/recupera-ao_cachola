soma = 0.0
total_notas = 0

print("Digite as notas dos alunos (ou digite -1 para encerrar):")

while True:
    nota = float(input("Nota: "))
    
    if nota == -1:
        break
        
    soma += nota
    total_notas += 1

if total_notas > 0:
    media = soma / total_notas
    print(f"\nQuantidade de notas lidas: {total_notas}")
    print(f"A média aritmética da turma é: {media:.2f}")
else:
    print("\nNenhuma nota válida foi registrada.")