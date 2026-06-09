class Restaurante:
    nome = ''
    categoria = ''
    ativo = False

restaurante_praça = Restaurante()
restaurante_praça.nome = "Praça"
restaurante_praça.categoria = "Italiana"

nome_do_restaurante = restaurante_praça.nome

if restaurante_praça.ativo:
    print("Restaurante Ativo")
else:
    print("Restaurante Inativo")

categoria = Restaurante.categoria
nome_do_restaurante = "Bistrô"

restaurante_pizza = Restaurante()
restaurante_pizza.nome = "Pizza Place"
restaurante_pizza.categoria = "Fast Food"
restaurante_pizza.ativo = True

print(nome_do_restaurante , restaurante_praça.categoria)