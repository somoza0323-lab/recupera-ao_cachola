usuario = input("Digite o nome de usuário: ")
senha = input("Digite a senha: ")

if usuario == "admin" and senha == "1234":
    print("Login efetuado com sucesso!")
else:
    print("Usuário ou senha inválidos.")