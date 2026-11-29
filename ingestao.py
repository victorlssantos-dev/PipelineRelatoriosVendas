from pathlib import Path
print(Path.cwd())

import pandas as pd
def carregar_dados(arquivo) :
    df = pd.read_csv(arquivo)
    return df

df = carregar_dados("vendas_2026_1000_registros.csv")

import pandas as pd
def limpar_dados(df):
    df = df.copy()
    df = df.drop_duplicates()
    df["cliente"] = df["cliente"].fillna("Não informado")
    df = df.dropna(subset=["quantidade", "preco_unitario"])
    df["data"] = pd.to_datetime(df["data"], format="mixed",dayfirst=True)
    df["quantidade"] = df["quantidade"].astype(int)
    df["preco_unitario"] = df["preco_unitario"].astype(float)
    return df

df_limpa = limpar_dados(df)
