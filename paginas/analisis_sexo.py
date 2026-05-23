import streamlit as stl
import pandas as pd
import plotly.express as px
from datos import cargar_mortalidad

def mostrar():
    stl.title("Análisis por Sexo")

    df = cargar_mortalidad()
    df = df.dropna(subset=["SEXO"])

    conteo = (
        df["SEXO"]
        .value_counts()
        .reset_index()
    )
    conteo.columns = ["Sexo", "Cantidad"]

    if len(conteo) >= 2:
        col1, col2 = stl.columns(2)

        with col1:
            stl.metric("Primer grupo (masculino)", conteo.iloc[0]["Cantidad"])

        with col2:
            stl.metric("Segundo grupo (femenino)", conteo.iloc[1]["Cantidad"])

    stl.subheader("Cantidad de fallecimientos por sexo")
    stl.dataframe(conteo, width="stretch")

    stl.subheader("Datos utilizados en el análisis")
    stl.dataframe(df, width="stretch", height=500)

    stl.write(
        "en esta sección se muestra la cantidad de fallecimientos por sexo, así como los datos utilizados para el análisis. puedes explorar los datos y descubrir insights relacionados con la variable sexo."
    )

    stl.subheader("muertes por el sexo")

    df_mortalidad = cargar_mortalidad()
    conteo_sexo = (
        df_mortalidad.groupby(["SEXO", "COD_MUERTE"])
        .size()
        .reset_index(name="Cantidad")
    )

    stl.dataframe(conteo_sexo, width="stretch", height=600)

    stl.write(
        "en esta tabla se muestra la cantidad de fallecimientos por sexo y por causa de muerte, puedes analizar la información a tu conveniencia."
    )

    conteo_causas = (
        df_mortalidad.groupby("COD_MUERTE")
        .size()
        .reset_index(name="Cantidad de Fallecimientos")
        .sort_values("Cantidad de Fallecimientos", ascending=False)
        .head(10)
        .rename(columns={"COD_MUERTE": "Código de Causa de Muerte"})
    )

    fig = px.bar(
        conteo_causas,
        x="Código de Causa de Muerte",
        y="Cantidad de Fallecimientos",
        title="Top 10 causas de muerte"
    )

    stl.plotly_chart(fig, use_container_width=True)

    stl.metric("Total fallecimientos", len(df))

