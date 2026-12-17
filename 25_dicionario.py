import os


# declaração de dicionário
usuario = {
    'nome':"Thiago Prado",
    'idade':"33",
    'email':"thiago@gmail.com",
    'cpf':"333.444.777-90"
}

os.system("cls")

#exibe dado por dado
print(f"Nome: {usuario.get('nome')}")
print(f"Idade: {usuario.get('idade')} anos")
print(f"E-mail: {usuario.get('email')}")
print(f"CPF: {usuario.get('cpf')}")