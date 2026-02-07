class Musica:
    def __init__(self, nome, artista, duracao):
        self.nome = nome
        self.artista = artista
        self.duracao = duracao
  
    def tocar(self):
        print(f"Tocando: {self.nome} - {self.artista}")

# Criando as instâncias (objetos)
musica1 = Musica("Bohemian Rhapsody", "Queen", "5:55")
musica1.tocar()
print(f"Duração: {musica1.duracao}")

musica2 = Musica("Imma Be", "Black Eyed Peas", "4:12")
musica2.tocar()
print(f"Duração: {musica2.duracao}")
