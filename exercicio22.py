letra = input("Informe a letra do suco (L - Laranja, M - Morango, A - Acerola, U - Uva): ").upper()

if letra == 'L':
    print("Suco: Laranja\nPrincipal Vitamina: Vitamina C")
elif letra == 'M':
    print("Suco: Morango\nPrincipal Vitamina: Vitamina A")
elif letra == 'A':
    print("Suco: Acerola\nPrincipal Vitamina: Vitamina C")
elif letra == 'U':
    print("Suco: Uva\nPrincipal Vitamina: Vitamina E")
else:
    print("Opção inválida.")