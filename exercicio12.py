texto = input("Digite um texto/palavra: ")
numero_inteiro = int(input("Digite um número inteiro: "))
numero_real = float(input("Digite um número real (com ponto): "))
letra = input("Digite apenas uma letra ou caractere: ")

# Tratando a entrada booleana convertendo para True se o usuário digitar 'verdadeiro'
valor_logico_input = input("Digite um valor lógico (verdadeiro/falso): ").lower()
valor_logico = True if valor_logico_input == "verdadeiro" else False

print("\n--- Valores digitados ---")
print(f"Cadeia: {texto}")
print(f"Inteiro: {numero_inteiro}")
print(f"Real: {numero_real}")
print(f"Caracter: {letra}")
print(f"Lógico: {valor_logico}")