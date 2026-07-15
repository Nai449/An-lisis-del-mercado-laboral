import pandas as pd


def limpiar_datos(df):

    # Eliminar duplicados
    df = df.drop_duplicates()

    # Eliminar filas vacías
    df = df.dropna()

    # Salario a entero
    df["salary"] = df["salary"].astype(int)

    return df