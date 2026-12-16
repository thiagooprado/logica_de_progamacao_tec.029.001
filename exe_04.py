# TODO: 
# Crie um programa em que  o usuário monta uma lista de nomes de
# pessoas, e o programa exibe a lista em ordem alfabética.


import os

# lista vazia
nomes = []

os.system("cls")

while True:
    print("1 - Inserir novo nome")
    print("2 - Exibir lista de nomes")
    print("3 - Sair do programa")

    opcao = input("Opção desejada: ").strip()
    os.system("cls")

    match opcao:
        case "1":
            nome = input("Informe o novo nome: ").strip().title()

            # insere novo nome na lista
            nomes.append(nome)

            os.system("cls")
            print("Nome cadastrado com sucesso!")
            continue

        case "2":
            # organiza a lista em ordem alfabética
            nomes.sort()

            for i, nome in enumerate(nomes, start=1):
                print(f"{i}º Nome:{nome}")

            input("\nPressione ENTER para continuar.")
            os.system("cls")
            continue

        case "3":
            break

        case _:
            print("Opção inválida!")
            continue
