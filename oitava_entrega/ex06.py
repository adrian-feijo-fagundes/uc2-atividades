import pandas as pd

# Lê os dados do arquivo CSV
df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

# Preenche a categoria ausente e calcula o valor total
df["categoria"] = df["categoria"].fillna("Não informada")
df["valor_total"] = df["quantidade"] * df["preco_unitario"]

# Seleciona somente as vendas com valor total superior a R$ 20
vendas_maiores_20 = df[df["valor_total"] > 20]

# Exporta o resultado sem incluir o índice como coluna
arquivo_saida = "vendas_acima_20.csv"
vendas_maiores_20.to_csv(arquivo_saida, index=False, encoding="utf-8-sig")

print(f"Arquivo {arquivo_saida} criado com sucesso!")
