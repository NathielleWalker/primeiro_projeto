class Pessoa:
    def __init__(self,nome):
        self.nome = nome #Atributo público

p = Pessoa("Ana")
print(p.nome) #Acessando de fora
p.nome = "Ana Silva" #Modificando de fora
print(p.nome)

class Conta: 
    def __init__ (self,saldo):
        self._saldo = saldo #Atributo protegido

c = Conta(100)
print(c._saldo) #Funciona, mas é considerado má prática! 

class Funcionario:
    def __init__(self,nome,cpf):
        self.nome = nome 
        self._cpf = cpf 

    def exibir_dados(self):
        print(f"Nome: {self.nome}, CPF: {self._cpf}")

f = Funcionario("Carlos", "123,456,789,-00")

print(f._Funcionario__cpf)