class Carro:
    def __init__ (self, modelo, ano):
        self.modelo = modelo
        self.ano = ano
        self.velocidade = 0
    def acelerar(self):
        print("acelerar o modelo: ", self.modelo, self.ano)
        #Codigo para acelerar o carro
    def frear(self):
        print("frear")
        #Cdigo para frear o carro
    def acenderFarol(self): 
        print("acender farol")
        #Codigo para acender o farol do carro

gol = Carro("gol", 1992)
gol.acelerar()
fusca = Carro ("fusca", 2000)
fusca.acelerar()


        #init: método construtor, é um método reservado do python
