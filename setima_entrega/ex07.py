# Exercício 7 — Reabrindo Tarefas

class Tarefa:
    def __init__(self, descricao):
        self.descricao = descricao
        self.concluida = False

    def concluir(self):
        self.concluida = True

    def reabrir(self):
        self.concluida = False

    def resumo(self):
        situacao = "Concluída" if self.concluida else "Pendente"
        return f"{self.descricao} - {situacao}"


def mostrar_menu():
    print("\n=== SISTEMA DE TAREFAS ===")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa pela descrição")
    print("4 - Reabrir tarefa pela descrição")
    print("5 - Mostrar quantidade de pendentes")
    print("0 - Sair")


def buscar_tarefa(tarefas, descricao):
    for tarefa in tarefas:
        if tarefa.descricao.lower() == descricao.lower():
            return tarefa
    return None


def contar_pendentes(tarefas):
    return sum(1 for tarefa in tarefas if not tarefa.concluida)


tarefas = []

while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ").strip().lower()

    match opcao:
        case "1":
            descricao = input("Digite a tarefa: ").strip()
            if not descricao:
                print("A descrição não pode ficar vazia.")
            elif buscar_tarefa(tarefas, descricao) is not None:
                print("Já existe uma tarefa com essa descrição.")
            else:
                tarefas.append(Tarefa(descricao))
                print("Tarefa adicionada.")

        case "2":
            if not tarefas:
                print("Nenhuma tarefa cadastrada.")
            else:
                for tarefa in tarefas:
                    print(tarefa.resumo())

        case "3":
            descricao = input("Digite a tarefa a concluir: ").strip()
            tarefa = buscar_tarefa(tarefas, descricao)

            if tarefa is None:
                print("Tarefa não encontrada.")
            elif tarefa.concluida:
                print("Essa tarefa já foi concluída.")
            else:
                tarefa.concluir()
                print("Tarefa concluída.")

        case "4":
            descricao = input("Digite a tarefa a reabrir: ").strip()
            tarefa = buscar_tarefa(tarefas, descricao)

            if tarefa is None:
                print("Tarefa não encontrada.")
            elif not tarefa.concluida:
                print("Essa tarefa já está pendente.")
            else:
                tarefa.reabrir()
                print("Tarefa reaberta.")

        case "5":
            print(f"Tarefas pendentes: {contar_pendentes(tarefas)}")

        case "0" | "sair":
            print("Encerrando o sistema...")
            break

        case _:
            print("Opção inválida.")
