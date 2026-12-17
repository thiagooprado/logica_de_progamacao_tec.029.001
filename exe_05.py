# TODO: exe_05.py
# Crie um programa em que o usuário possa cadastrar quantos
# usuários quiser, com os seguintes dados:
# - Nome
# - Idade
# - E-mail
# - CPF
# - Telefone
# Ao final, o programa exibe a lista com os dados dos usuários
# cadastrados.


import os

# lista de dicionarios
usuarios = []

os.system("cls")

while True:
    print("1 - Cadastrar novo usuário")
    print("2 - Exibir usuários cadastrados")
    print("3 - Sair do programa")

    opcao = input("Opção desejada: ").strip()
    os.system("cls")

    match opcao:
        case "1":
            # cadastro do usuario
            nome = input("Informe o nome: ").strip().title()
            idade = int(input("Informe a idade: "))
            email = input("Informe o e-mail: ").strip()
            cpf = input("Informe o CPF: ").strip()
            telefone = input("Informe o telefone: ").strip()

            # cria o dicionario do usuario
            usuario = {
                'nome': nome,
                'idade': idade,
                'email': email,
                'cpf': cpf,
                'telefone': telefone
            }

            # adiciona o usuario na lista
            usuarios.append(usuario)

            os.system("cls")
            print("Usuário cadastrado com sucesso!")
            continue

        case "2":
            # exibe os usuarios cadastrados
            for usuario in usuarios:
                for chave, valor in usuario.items():
                    print(f"{chave.capitalize()}: {valor}")
                print(f"\n{'-'*40}\n")

            input("Pressione ENTER para continuar.")
            os.system("cls")
            continue

        case "3":
            break

        case _:
            print("Opção inválida!")
            continue