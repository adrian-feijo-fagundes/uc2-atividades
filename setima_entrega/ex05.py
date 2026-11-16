# Exercício 5 — Aluno com Notas

class Aluno:
    def __init__(self, nome):
        self.nome = nome
        self.notas = []

    def adicionar_nota(self, nota):
        if 0 <= nota <= 10:
            self.notas.append(nota)
            return True

        return False

    def calcular_media(self):
        if len(self.notas) == 0:
            return None

        return sum(self.notas) / len(self.notas)


aluno1 = Aluno("Ana")
aluno2 = Aluno("Bruno")

print("Nota 8 aceita?", aluno1.adicionar_nota(8))
print("Nota 6 aceita?", aluno1.adicionar_nota(6))
print("Nota -1 aceita?", aluno1.adicionar_nota(-1))
print("Nota 11 aceita?", aluno1.adicionar_nota(11))

media = aluno1.calcular_media()
if media is not None:
    print(f"Média de {aluno1.nome}: {media:.1f}")
else:
    print(f"{aluno1.nome} ainda não possui notas.")

print(f"Notas de {aluno1.nome}:", aluno1.notas)
print(f"Notas de {aluno2.nome}:", aluno2.notas)
