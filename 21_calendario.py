import calendar
import os


os.system("cls")

while True:
    print("1 - Consultar calendário ")
    print("2 - Sair do programa ")
    opcao = input("Informe a opção desejada: ").strip()
    match opcao:
        case"1":
            ano = int(input("Informe o ano: "))
            mes = int(input("Informe o número do mês desejado: "))

            os.system("cls")
            if mes <= 12 or mes >= 1:
                print(calendar.month(ano,mes))
            else:
                print("numero do mes invalido!")
            continue
        case "2":
            break