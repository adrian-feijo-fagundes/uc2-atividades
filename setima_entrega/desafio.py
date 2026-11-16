# Desafio — Biblioteca com Objetos

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def emprestar(self):
        if not self.disponivel:
            return False

        self.disponivel = False
        return True

    def devolver(self):
        if self.disponivel:
            return False

        self.disponivel = True
        return True

    def resumo(self):
        situacao = "Disponível" if self.disponivel else "Emprestado"
        return f"{self.titulo} - {self.autor} - {situacao}"


def buscar_livro(livros, titulo):
    for livro in livros:
        if livro.titulo.lower() == titulo.lower():
            return livro

    return None


def mostrar_menu():
    print("\n=== BIBLIOTECA ===")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Emprestar livro pelo título")
    print("4 - Devolver livro pelo título")
    print("5 - Mostrar quantidade de livros disponíveis")
    print("0 - Sair")


livros = []

while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ").strip().lower()

    match opcao:
        case "1":
            titulo = input("Título: ").strip()
            autor = input("Autor: ").strip()

            if not titulo or not autor:
                print("Título e autor não podem ficar vazios.")
            elif buscar_livro(livros, titulo) is not None:
                print("Já existe um livro cadastrado com esse título.")
            else:
                livros.append(Livro(titulo, autor))
                print("Livro cadastrado com sucesso.")

        case "2":
            if not livros:
                print("Nenhum livro cadastrado.")
            else:
                for livro in livros:
                    print(livro.resumo())

        case "3":
            titulo = input("Título do livro para emprestar: ").strip()
            livro = buscar_livro(livros, titulo)

            if livro is None:
                print("Livro não encontrado.")
            elif livro.emprestar():
                print("Livro emprestado com sucesso.")
            else:
                print("Esse livro já está emprestado.")

        case "4":
            titulo = input("Título do livro para devolver: ").strip()
            livro = buscar_livro(livros, titulo)

            if livro is None:
                print("Livro não encontrado.")
            elif livro.devolver():
                print("Livro devolvido com sucesso.")
            else:
                print("Esse livro já está disponível.")

        case "5":
            disponiveis = sum(1 for livro in livros if livro.disponivel)
            print(f"Livros disponíveis: {disponiveis}")

        case "0" | "sair":
            print("Encerrando o sistema...")
            break

        case _:
            print("Opção inválida.")
