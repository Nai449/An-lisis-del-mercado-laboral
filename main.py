import pandas as pd

df = pd.read_csv("dataset.csv")

print(df.head())

print(df.info())

from analisis import salario_promedio
from analisis import top_empresas
from analisis import salario_por_puesto
from analisis import salario_por_pais
from analisis import habilidades
from analisis import remoto

salario_promedio(df)
top_empresas(df)
salario_por_puesto(df)
salario_por_pais(df)
habilidades(df)
remoto(df)