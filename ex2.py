import pandas as pd
import plotly.express as px

df = pd.read_csv("basededados/vendas_industriais_500.csv")
print(df.head())

df_agrupado = df.groupby("produto", as_index=False)["faturamento_rs"].sum()
df_agrupado = df_agrupado.sort_values("faturamento_rs", ascending=True)

fig = px.bar(
    df_agrupado,
    x="faturamento_rs",
    y="produto",
    color="produto",
    orientation="h",
    title="Faturamento total por produto"
)

fig.update_layout(
    xaxis_title="Faturamento (R$)",
    yaxis_title="Produto",
    showlegend=False
)

fig.show()

fig = px.bar(
    df_agrupado,
    x="faturamento_rs",
    y="produto",
    color="produto",
    orientation="h",
    color_discrete_map={
        "Motor elétrico": "red",
        "Produto A": "blue",
        "Sensor indutivo": "green"
    },
    title="Faturamento total por produto"
)