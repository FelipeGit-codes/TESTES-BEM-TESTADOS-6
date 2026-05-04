import os
from dataclasses import dataclass

os.system("cls")

# Definindo uma classe.
@dataclass
class Pet:
    nome: str
    idade: int
    raca: str

    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Idade: {self.idade}')
        print(f'Raça: {self.raca}')



print('= Solicitando dados do cliente =')
cliente =  Pet(
    nome= input('Digite o nome do seu pet: '),
    idade= int(input('Digite a idade do seu pet: ')),
    raca= input('Digite a raça do seu pet: ')
)

@dataclass
class Pet:
    nome: str
    idade: int
    raca: str

    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Idade: {self.idade}')
        print(f'Raça: {self.raca}')



print('\n = Solicitando dados do cliente =')
cliente =  Pet(
    nome= input('Digite o nome do seu pet: '),
    idade= int(input('Digite a idade do seu pet: ')),
    raca= input('Digite a raça do seu pet: ')
)

print('\n= Exibindo dados do pet =')
print("="*30)
cliente.mostrar_dados()
print("="*30)
cliente.mostrar_dados()
print("="*30)