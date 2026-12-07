import pandas as pd

# Lê os dados do arquivo CSV
df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

# Mostra as três primeiras linhas
print("=== PRIMEIRAS TRÊS LINHAS ===")
print(df.head(3))

# Mostra a quantidade de registros
print("\n=== QUANTIDADE DE REGISTROS ===")
print(len(df))

# Mostra os nomes das colunas
print("\n=== COLUNAS ===")
print(df.columns)

# Conta quantos produtos diferentes existem
print("\n=== PRODUTOS DIFERENTES ===")
print(df["produto"].nunique())
