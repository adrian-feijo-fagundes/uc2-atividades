# Exercício 4 — Retângulo

class Retangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura

    def calcular_perimetro(self):
        return 2 * (self.base + self.altura)


retangulo = Retangulo(5, 3)

print("Área:", retangulo.calcular_area())
print("Perímetro:", retangulo.calcular_perimetro())
