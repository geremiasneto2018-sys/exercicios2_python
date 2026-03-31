usuario_correto = "enygma"
senha_correta = "dylen123"

while True:
    usuario = input("usuario: ")
    senha = input("senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print("login realizado com sucesso!")
        break
    else:
        print("usuario ou senha incorretos!")