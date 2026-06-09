class Carro:
    def __init__(self, modelo ="", cor="", ano=0):
        self.modelo = modelo
        self.cor = cor
        self.ano = ano

    def __str__(self):
        return f"{self.modelo}|{self.cor}|{self.ano}"

class Restaurante:
    def __init__(self, nome="",categoria="",ativo=False,franquias = 0,funcionarios = 0):
        self.nome = nome
        self.categoria = categoria
        self.ativo = ativo
        self.franquias =  franquias
        self.funcionarios = funcionarios

    def __str__(self):
        return f"{self.nome}|{self.categoria}"

class Cliente:
    lista = []

    def __init__(self, nome="", sexo="", idade=0, frequente = False):
        self.nome = nome
        self.sexo = sexo
        self.idade = idade
        self.frequente = frequente
        Cliente.lista.append(self)

    def lista_clientes():
        for cliente in Cliente.lista:
            print(f"{cliente.nome} | {cliente.sexo} | {cliente.idade}")

carro1=Carro("SUV","Branco",2018)
rest1 = Restaurante("Fazenda","Self-Service",True,3,15)
cliente1 = Cliente("Juan","Masculino",18,True)
cliente1 = Cliente("Herminia","Feminino",53)
cliente1 = Cliente("Laercio","Masculino",45)

print(carro1)
print(rest1)
Cliente.lista_clientes()
