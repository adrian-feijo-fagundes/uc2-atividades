# Exercício 2 — Apresentação de um Produto

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def resumo(self):
        return f"{self.nome} - R$ {self.preco:.2f}"


produto = Produto("Caderno", 15.5)
print(produto.resumo())
