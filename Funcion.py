def top_empresas(df):

    print(df["company"].value_counts().head(10))