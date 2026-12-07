import pandas as pd

# Lê os dados do arquivo CSV
df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

# Preenche a categoria que está ausente
df["categoria"] = df["categoria"].fillna("Não informada")

# Calcula o valor total de cada venda
df["valor_total"] = df["quantidade"] * df["preco_unitario"]

# Exibe somente as colunas solicitadas
print(df[["produto", "valor_total"]])
