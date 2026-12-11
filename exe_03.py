# TODO: exe_03.py
# Crie um programa para um cinema, onde o usuário informa o nome
# e a idade, e em seguida, limpa o terminal e exibe uma lista de
# 5 filmes, suas respectivas salas e a classificação indicativa.
# O usuário deverá escolher a sala do filme desejado, e o programa
# devera imprimir o ingresso e encerrar, caso o usuário tenha a 
# idade mínima para ver o pfilme. Senão, o programa deve bloquear
# a entrada do usuário e re-exibir o menu para que o mesmo possa 
# escolher outro filme.

# Entrada de dados
import os

nome = input("Digite seu nome: ").strip().title()
idade = int(input("Digite sua idade: "))

filmes = {
    "1": {"nome": "Vida de Inseto", "sala": 1, "classificacao": 0},
    "2": {"nome": "Homem de Ferro", "sala": 2, "classificacao": 10},
    "3": {"nome": "Vingadores", "sala": 3, "classificacao": 12},
    "4": {"nome": "Deadpool", "sala": 4, "classificacao": 16},
    "5": {"nome": "Cidade Fantasma", "sala": 5, "classificacao": 18}
}

while True:
    os.system("cls")

    print(" **** CINEMAIS **** ")
    print("1 - Vida de Inseto   | Sala 1 | Livre")
    print("2 - Homem de Ferro   | Sala 2 | 10 anos")
    print("3 - Vingadores       | Sala 3 | 12 anos")
    print("4 - Deadpool         | Sala 4 | 16 anos")
    print("5 - Cidade Fantasma  | Sala 5 | 18 anos")

    escolha = input("\nEscolha a sala do filme: ")

    if escolha in filmes:
        filme = filmes[escolha]

        if idade >= filme["classificacao"]:
            print("\n ----- INGRESSO ----- ")
            print(f"Nome: {nome}")
            print(f"Filme: {filme['nome']}")
            print(f"Sala: {filme['sala']}")
            print(f"Classificação: {filme['classificacao']} anos")
            print("**********  BOM FILME 🎥  **********")
            break
        else:
            print("\nEntrada não permitida!")
            print("Você não possui idade suficiente para este filme.")
            input("\nPressione ENTER para escolher outro filme.")
    else:
        print("\nOpção inválida!")
        input("\nPressione ENTER para tentar novamente.")

