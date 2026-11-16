# Exercício 3 — Contador

class Contador:
    def __init__(self):
        self.valor = 0

    def incrementar(self):
        self.valor += 1

    def zerar(self):
        self.valor = 0


contador1 = Contador()
contador2 = Contador()

for _ in range(3):
    contador1.incrementar()

print("Contador 1:", contador1.valor)
print("Contador 2:", contador2.valor)

contador1.zerar()
print("Contador 1 após zerar:", contador1.valor)
