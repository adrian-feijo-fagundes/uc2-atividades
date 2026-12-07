import pandas as pd

# Lê os dados do arquivo CSV
df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

# Preenche a categoria ausente e calcula o valor total
df["categoria"] = df["categoria"].fillna("Não informada")
df["valor_total"] = df["quantidade"] * df["preco_unitario"]

# Filtra as vendas com valor total superior a R$ 20
vendas_maiores_20 = df[df["valor_total"] > 20]

print("=== VENDAS ACIMA DE R$ 20 ===")
print(vendas_maiores_20)

# Filtra somente os registros de caneta
vendas_caneta = df[df["produto"] == "Caneta"]

print("\n=== VENDAS DE CANETA ===")
print(vendas_caneta)
