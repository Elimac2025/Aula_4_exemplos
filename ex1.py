# Exemplo com pandas e biblioteca plotly

import pandas as pd # importa a biblioteca pandas
import plotly.express as px # importa a plotly

df = pd.read_csv("basededados/vendas_industriais_500.csv") # importa a base de dados

print(df.head())