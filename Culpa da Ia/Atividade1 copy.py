import os
from dataclasses import dataclass

os.system("cls")

# Definindo uma classe.
@dataclass
class Funcionario:
    nome: str
    email: str
    telefone: str

    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'E-mail: {self.email}')
        print(f'Telefone: {self.telefone}')

lista_funcionarios = []

print('Solicitando dados')
while True:
    funcionario = Funcionario(
        nome= input('Digite seu nome: '),
        email= input('Digite seu email: '),
        telefone= input('Digite seu telefone: ')
    )
    lista_funcionarios.append(funcionario)

    adicionar = input('Deseja adicionar outro funcionário? [SIM/NÃO]: ').upper

    if adicionar == 'NÃO':
        break

with open('dados_funcionarios.txt', 'r') as arquivo_funcionarios:
    for funcionario in lista_funcionarios:
        arquivo_funcionarios.write(f'{funcionario.nome} - {funcionario.email} - {funcionario.telefone}\n')

print('Arquivo salvo com sucesso!')


print('= Solicitando dados do funcionário =')
funcionario =  Funcionario(
    nome= input('Digite seu nome: '),
    email= input('Digite seu email: '),
    telefone= input('Digite seu telefone: ')
)

