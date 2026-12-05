# Exemplo com pandas e biblioteca plotly

import pandas as pd
import plotly.express as px

df = pd.read_csv("basededados/vendas_industriais_500.csv")
print(df.head())

df_agrupado = df.groupby("produto", as_index=False)["faturamento_rs"].sum()

fig = px.bar(
    df_agrupado,
    x="produto",
    y="faturamento_rs",
    color="produto",
    title="Faturamento total por produto"
)

fig.update_layout(
    xaxis_title="Produto",
    yaxis_title="Faturamento (R$)",
    showlegend=False
)

fig.show()