import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(
    page_title="Análisis del mercado laboral en IA",
    layout="wide"
)


df = pd.read_csv("dataset.csv")

#TITULO

st.title("📊Análisis del mercado laboral en IA")

st.markdown("Análisis del mercado laboral de Inteligencia Artificial y Ciencia de Datos")

#SIDEBAR

st.sidebar.header("Filtros")

paises = ["Todos"] + sorted(df["location"].unique().tolist())

pais = st.sidebar.selectbox(
    "Selecciona un país",
    paises
)

if pais != "Todos":
    df = df[df["location"] == pais]

# KPis

st.subheader("Indicadores principales")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "👨‍🦰👩‍🦰 Vacantes",
    len(df)
)

col2.metric(
    "💰 Salario Promedio",
    f"${df['salary'].mean():,.0f}"
)

col3.metric(
    "🏣 Empresas",
    df["company"].nunique()
)

col4.metric(
    "🌍 Países",
    df["location"].nunique()
)



st.subheader("Dataset")

st.dataframe(df)



st.subheader("Salario promedio por puesto")

salarios_puesto = (
    df.groupby("job_title")["salary"]
    .mean()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots()

salarios_puesto.plot(
    kind="bar",
    ax=ax
)

plt.xticks(rotation=45)

st.pyplot(fig)



st.subheader("Salario promedio por país")

salario_pais = (
    df.groupby("location")["salary"]
    .mean()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots()

salario_pais.plot(
    kind="bar",
    ax=ax
)

plt.xticks(rotation=45)

st.pyplot(fig)



st.subheader("Habilidades más solicitadas")

skills = df["required_skill"].value_counts()

fig, ax = plt.subplots()

skills.plot(
    kind="bar",
    ax=ax
)

plt.xticks(rotation=45)

st.pyplot(fig)


st.subheader("Distribución de salarios")

fig, ax = plt.subplots()

ax.hist(
    df["salary"],
    bins=10
)

ax.set_xlabel("Salario")
ax.set_ylabel("Cantidad")

st.pyplot(fig)



st.subheader("Modalidad de trabajo remoto")

remoto = df["remote_ratio"].value_counts()

fig, ax = plt.subplots()

remoto.plot(
    kind="pie",
    autopct="%1.1f%%",
    ax=ax
)

ax.set_ylabel("")

st.pyplot(fig)



st.subheader("Top empresas")

empresas = df["company"].value_counts().head(10)

fig, ax = plt.subplots()

empresas.plot(
    kind="bar",
    ax=ax
)

plt.xticks(rotation=45)

st.pyplot(fig)



st.subheader("Conclusiones")

empresa_top = df["company"].value_counts().idxmax()

skill_top = df["required_skill"].value_counts().idxmax()

salario_promedio = df["salary"].mean()

st.write(f"✅ Salario promedio: ${salario_promedio:,.0f}")

st.write(f"✅ Habilidad más solicitada: {skill_top}")

st.write(f"✅ Empresa con más vacantes: {empresa_top}")

st.write(f"✅ Total de vacantes analizadas: {len(df)}")