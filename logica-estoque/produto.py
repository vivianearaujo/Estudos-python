class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def exibir_dados(self):
        print(f"Produto: {self.nome} | Preço: R${self.preco} | Estoque: {self.quantidade}")

    def adicionar_estoque(self, quantidade_nova):
        self.quantidade += quantidade_nova
        print(f"--- {quantidade_nova} unidades de {self.nome} adicionadas! ---")

# --- Testando o código ---
p1 = Produto("Teclado Mecânico", 150.00, 10)
p1.exibir_dados()

p1.adicionar_estoque(5)
p1.exibir_dados()
