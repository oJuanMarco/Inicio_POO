class Livro:
    def __init__(self,titulo="",autor="",ano_publicacao=0):
        self._titulo=titulo
        self._autor=autor
        self._ano_publicacao=ano_publicacao
        self._disponivel=True

    def __str__(self):
        return f"O livro {self._titulo} foi publicado em {self._ano_publicacao} por {self._autor} => {self.disponivel}"

    @property
    def disponivel(self):
        return "Disponivel" if self._disponivel else "Indisponivel"

    def emprestar(self):
        self._disponivel = not self._disponivel

    @staticmethod
    def verificar_disponibilidade(ano_publicação):
        livros_disponiveis = [livro for livro in Livro.livros if livro._ano_publicacao == ano_publicação and livro._disponivel]
        return livros_disponiveis