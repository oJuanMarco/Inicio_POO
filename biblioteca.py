from pratica.exercicio7 import Livro

livro1=Livro("Senhor dos anéis","Tolkien",1880)
livro2=Livro("Harry Potter","J.K.Rowling",1999)

print(livro1)
print(livro2)

livro1.emprestar()

print(livro1)
print(livro2)

ano_especifico = 2020
livros_disponiveis_ano = Livro.verificar_disponibilidade(ano_especifico)
print(f"Livros disponíveis em {ano_especifico}: {livros_disponiveis_ano}")