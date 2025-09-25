class Livro:
    def __init__(self, titulo, autor, ano_publicacao, preco, quantidade_estoque): #classe construtora ela pega a inforamação e passa pro self
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.preco = preco
        self.quantidade_estoque = quantidade_estoque

    def exibir_dados (self):
        print(f"O título do livro: {self.titulo} \nautor: {self.autor} \npublicado em: {self.ano_publicacao} \npreco: {self.preco} \nquantidade no estoque: {self.quantidade_estoque} \n")

    def vender(self, quantidade):
        if quantidade <= self.quantidade_estoque: 
            self.quantidade_estoque -= quantidade
            print(f"Venda realizada com sucesso! Novo estoque é {self.quantidade_estoque}\n")
        else:
            print("Erro: não há estoque suficiente")

    def adicionar_estoque(self, quantidade_vendas):
        self.quantidade_estoque += quantidade_vendas
        print(f"Estoque atualizado! Novo total: {self.quantidade_estoque}\n")
 
Romance = Livro("Amor de Redenção", "Francine Rivers", 1990, "R$45,00", 10)
Romance.exibir_dados()
Romance.vender(9)

Percy = Livro("Percy Jackson", "Rick Riordan", 2005, "R$53,00", 15)
Percy.exibir_dados()
Percy.adicionar_estoque(10)
