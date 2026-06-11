peso = float(input("Digite seu peso (kg): "))
altura = float(input("Digite sua altura (m): "))

imc = peso / (altura * altura)

print(f"\ Seu IMC é: {imc:.2f}")

if imc < 18.5:
    print("Indicador: Magreza")
elif 18.5 <= imc <= 24.9:
    print("Indicador: Normal")
elif 24.9 < imc <= 30.0:
    print("Indicador: Sobrepeso")
else:
    print("Indicador: Obesidade")