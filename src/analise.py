

import pandas as pd

df = pd.read_csv("../data/vendas.csv")

df["faturamento"] = df["quantidade"] * df["preco"]

print("Faturamento total:")
print(df["faturamento"].sum())

print("\nFaturamento por produto:")
print(df.groupby("produto")["faturamento"].sum())
