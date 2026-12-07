import pandas as pd

# Lê os dados do arquivo CSV
df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

# Soma a quantidade vendida de cada produto e ordena do maior para o menor
unidades_por_produto = (
    df.groupby("produto")["quantidade"]
    .sum()
    .sort_values(ascending=False)
)

print("=== QUANTIDADE DE UNIDADES POR PRODUTO ===")
print(unidades_por_produto)

# Mostra o produto que teve a maior quantidade de unidades vendidas
print(f"\nProduto que lidera: {unidades_por_produto.index[0]}")
