class Musica:
    nome = ''
    artista = ''
    duracao = 0

musica1 = Musica()
musica1.nome = "Remember the time"
musica1.artista = "Michael Jackson"
musica1.duracao = 4 

musica2 = Musica()
musica2.nome = "In the night"
musica2.artista = "The Weekend"
musica2.duracao = 3 

musica3 = Musica()
musica3.nome = "Runaway Baby"
musica3.artista = "Bruno Mars"
musica3.duracao = 2

print(vars(musica1))
print(vars(musica2))
print(vars(musica3))