# Exercício 1 — Cadastro de Livros

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor


livro1 = Livro("O Hobbit", "J. R. R. Tolkien")
livro2 = Livro("1984", "George Orwell")

print("Antes da alteração:")
print(f"{livro1.titulo} - {livro1.autor}")
print(f"{livro2.titulo} - {livro2.autor}")

livro1.titulo = "O Senhor dos Anéis"

print("\nDepois da alteração:")
print(f"{livro1.titulo} - {livro1.autor}")
print(f"{livro2.titulo} - {livro2.autor}")
