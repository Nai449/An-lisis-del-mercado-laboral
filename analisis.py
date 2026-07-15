def salario_promedio(df):

    promedio = df["salary"].mean()

    print(f"Salario promedio: ${promedio:,.2f}")

def top_empresas(df):

    print("\n Empresas con más vacantes")

    print(df["company"].value_counts())

def salario_por_puesto(df):

    print("\n Salario promedio por puesto")

    print(df.groupby("job_title")["salary"].mean().sort_values(ascending=False))

def salario_por_pais(df):

    print("\n Salario promedio por país")

    print(df.groupby("location")["salary"].mean().sort_values(ascending=False))

def habilidades(df):

    print("\n Habilidades más solicitadas")

    print(df["required_skill"].value_counts())

def remoto(df):

    print("\n Distribución de trabajo remoto")

    print(df["remote_ratio"].value_counts())