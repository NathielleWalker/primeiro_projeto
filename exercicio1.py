class Caneta:
    def __init__ (self, marca, cor):
        self.marca = marca
        self.cor = cor
    def escrever (self):
        print ("a caneta é: ", self.marca, "de cor: " ,self.cor)
        # codigo para definir as caracteristicas da caneta
    
faber = Caneta ("Faber Castell", "Azul")
faber.escrever()
bic = Caneta ("BIC", "Preta")
bic.escrever()

