class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario
        self.__cargo = "funcionario"

    def get_cargo(self):
        return self.__cargo

    def promover(self):
        self.salario *= 1.10

    def exibir_informacoes(self):
        return (self.nome, self.__cargo, self.salario)

class Gerente(Funcionario):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self._Funcionario__cargo = "Gerente"
        self.__bonus = bonus
    
    def get__bonus(self):
        return self._bonus
    
    def promover(self, novo_bonus):
        aumento = self.salario * 0,15
        adicional_bonus =  self.salario * (self.__bonus / 100)
        self.salario += aumento + adicional_bonus

    def set_bonus(self, novo_bonus):
        self.__bonus = novo_bonus
    
    def exibir_informacoes(self):
        return[self.nome, self.__cargo, self.salario]


# Criando um funcionário comum
func1 = Funcionario("João Silva", 3000)
print("--- Informações Iniciais do Funcionário ---")
exibir_informacoes_func1 = func1.exibir_informacoes()
print(exibir_informacoes_func1[0], exibir_informacoes_func1[1], exibir_informacoes_func1[2])

