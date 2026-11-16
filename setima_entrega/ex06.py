# Exercício 6 — Resultados de Classificação

class ResultadoClassificacao:
    def __init__(self, categoria, confianca):
        self.categoria = categoria
        self.confianca = confianca

    def eh_confiavel(self, limite=0.8):
        return self.confianca >= limite


resultados = [
    ResultadoClassificacao("Gato", 0.95),
    ResultadoClassificacao("Cachorro", 0.8),
    ResultadoClassificacao("Pássaro", 0.6)
]

for resultado in resultados:
    print(
        f"Categoria: {resultado.categoria} | "
        f"Confiança: {resultado.confianca:.2f} | "
        f"Confiável: {resultado.eh_confiavel()}"
    )
