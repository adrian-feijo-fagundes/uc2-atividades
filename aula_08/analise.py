import pandas as pd

dados = {
    "produto": ["Caderno", "Caneta", "Lápis"],
    "quantidade": [3, 10, 8]
}

exemplo = pd.DataFrame(dados)
print(exemplo)

df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")
print(df)

print("# Primeiras cinco linhas")
print(df.head())

print("# Quantidade de linhas e colunas")
print(df.shape)

print("# Nomes das colunas")
print(df.columns)

print("# Tipos de dados e quantidade de valores preenchidos")
df.info()

print("# Resumo estatístico das colunas numéricas")
print(df.describe())

print(df["produto"].nunique())
print(df["categoria"].nunique())
print(df["quantidade"].nunique())
print(df["preco_unitario"].nunique())