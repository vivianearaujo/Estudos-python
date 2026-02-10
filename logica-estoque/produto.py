class Produto:
  def __init__(self, nome, preco, estoque):
    self.nome = nome
    self.preco = preco
    self.estoque = estoque
    
  def vender(self, quantidade):
    if quantidade <= self.estoque:
      self.estoque -= quantidade
      return True
    else: 
      print("Acabou o estoque!")
      return False
      
  #Aqui o desconto não está sendo utilizado. Seria para opção futura.
  def descontar(self, porcentagem):
    self.preco -= (self.preco * (porcentagem / 100))
    print(f"O novo preço de {self.nome} com desconto é R$ {self.preco:.2f}")

class Carrinho:
  def __init__(self):
    self.itens = []

  def adicionar(self, objeto_produto, quantidade):
    self.itens.append({"produto": objeto_produto, "quantidade": quantidade})
    
  def finalizar_venda(self):
    soma = 0
    for item in self.itens:
      produto = item["produto"]
      quantidade = item["quantidade"]

      if produto.vender(quantidade): 
          valor_item = produto.preco * quantidade
          soma += valor_item
      else:
          print(f"Não cobramos o {produto.nome} pois acabou.")
    print(f"O total da venda: R$ {soma:.2f} ")
    self.itens = []

p1 = Produto("Teclado", 150, 5)
p2 = Produto("Mouse", 80, 10)

meu_carrinho = Carrinho()

qtde_teclado = int(input("Informe a quantidade de teclado: "))
qtde_mouse = int(input("Informe a quantidade de mouse: "))

meu_carrinho.adicionar(p1, qtde_teclado)
meu_carrinho.adicionar(p2, qtde_mouse)
meu_carrinho.finalizar_venda()

print(f"A quantidade do estoque é: {p1.estoque}")
print(f"Itens no carrinho: {len(meu_carrinho.itens)}")
