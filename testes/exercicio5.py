class Pessoa:
    def __init__(self,nome="",idade = 0,profissao=""):
        self._nome=nome
        self._idade=idade
        self._profissao=profissao

    def __str__(self):
        return f"{self._nome} tem {self._idade} anos e trabalha com {self._profissao}"

    def aniversario(self):
        self._idade += 1

    @property
    def saudacao(self):
        return f"Seja bem vindo(a) {self._profissao}!"


pessoa1 = Pessoa(nome='Alice', idade=25, profissao='Engenheira')
pessoa2 = Pessoa(nome='Luiza', idade=30, profissao='Desenvolvedor')
pessoa3 = Pessoa(nome='Jaque', idade=22)

print("Informações Iniciais:")
print(pessoa1)
print(pessoa2)
print(pessoa3)
print()

pessoa1.aniversario()
pessoa3.aniversario()

print("Informações após aniversário:")
print(pessoa1)
print(pessoa3)
print()

print(pessoa1.saudacao)
print(pessoa2.saudacao)
print(pessoa3.saudacao)