import openpyxl
import pandas as pd
def carregar_dados(arquivo) :
    df = pd.read_csv(arquivo)
    return df

df = carregar_dados("vendas_2026_1000_registros.csv")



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


def analise_vendas(df):
    df = df.copy()
    df["faturamento"] = df["quantidade"] * df["preco_unitario"]  # tudo minúsculo

    # 1. Por categoria
    por_categoria = (
        df.groupby("categoria", as_index=False)
        .agg(
            quantidade_total=("quantidade", "sum"),
            faturamento_total=("faturamento", "sum"),
            ticket_medio=("faturamento", "mean"),
        )
        .sort_values(by="faturamento_total", ascending=False)
    )
    por_categoria["ticket_medio"] = por_categoria["ticket_medio"].round(2)

    # 2. Por produto
    por_produto = (
        df.groupby("produto", as_index=False)
        .agg(
            quantidade_total=("quantidade", "sum"),
            faturamento_total=("faturamento", "sum"),
            ticket_medio=("faturamento", "mean"),
        )
        .sort_values(by="faturamento_total", ascending=False)
    )
    por_produto["ticket_medio"] = por_produto["ticket_medio"].round(2)

    # 3. Resumo geral (KPIs)

    resumo_geral = pd.DataFrame(
        {
            "Indicador": [
                "Faturamento Total",
                "Total de Pedidos",
                "Quantidade Total de Itens",
                "Faturamento Médio",
            ],
            "Valor": [
                round(df["faturamento"].sum(), 2),
                len(df),
                int(df["quantidade"].sum()),
                round(df["faturamento"].mean(), 2),
            ],
        }
    )
    return {
        "Resumo_Geral": resumo_geral,
        "Por_Categoria": por_categoria,
        "Por_Produto": por_produto,
        "Vendas_Limpas": df,
    }

relatorios = analise_vendas(df_limpa)
print(relatorios["Resumo_Geral"])


def exportar_excel(df, nome_arquivo, nome_aba):
        df.to_excel(nome_arquivo, sheet_name=nome_aba, index=False)


exportar_excel(relatorios["Vendas_Limpas"], "Relatorios.xlsx", "Vendas_Limpas")


