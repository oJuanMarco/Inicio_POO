class Conta_Bancaria():
    def __init__(self,titular = "",saldo = 0, ativo = False):
        self._titular = titular
        self._saldo = saldo
        self._ativo = ativo
    
    def __str__(self):
        return f"Titular : {self._titular} \n Saldo : {self._saldo} \n Atividade : {self._ativo}"

    def ativar_conta(cls):
        cls._ativo = True

class ContaBancariaPythonica:
    def __init__(self, titular, saldo):
        self._titular = titular
        self._saldo = saldo
        self._ativo = False

    @property
    def titular(self):
        return self._titular

    @property
    def saldo(self):
        return self._saldo

    @property
    def ativo(self):
        return self._ativo
    
    def ativar_conta(self):
        self._ativo = True

class ClienteBanco:
    def __init__(self, nome, idade, endereco, cpf, profissao):
        self.nome = nome
        self.idade = idade
        self.endereco = endereco
        self.cpf = cpf
        self.profissao = profissao

    @classmethod
    def criar_conta(cls, titular, saldo_inicial):
        conta = ContaBancariaPythonica(titular, saldo_inicial)
        return conta

conta1 = Conta_Bancaria("Jefferson",5000)
conta2 = Conta_Bancaria("Kleber",15000)
conta2.ativar_conta()

print(conta1)
print(conta2)

conta3 = ContaBancariaPythonica("Jorge",8000)
print(conta3._titular)

cliente1 = ClienteBanco("Ana", 30, "Rua A", "123.456.789-01", "Backend")
cliente2 = ClienteBanco("Luiza", 25, "Rua B", "987.654.321-01", "Estudante")
cliente3 = ClienteBanco("Vinny Neves", 40, "Rua C", "111.222.333-44", "Frontend")

conta_cliente1 = ClienteBanco.criar_conta("Ana", 2000)
print(f"Conta de {conta_cliente1.titular} criada com saldo inicial de R${conta_cliente1.saldo}")