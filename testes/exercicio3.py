class Musica:
    def __init__(self, nome ="",artista="",duracao=0):
        self.nome = nome
        self.artista = artista
        self.duracao = duracao

    def __str__(self):
        return f"{self.nome} | {self.artista} | {self.duracao}"

musica1 = Musica("Remember the time","Michael Jackson",5)
musica2 = Musica("In the night","The Weekend", 4)
musica3 = Musica("Runaway Baby","Bruno Mars",3)

print(musica1)
print(musica2)
print(musica3)