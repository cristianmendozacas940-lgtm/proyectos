import streamlit as stl
from datos import cargar_causas
from datos import cargar_mortalidad

def mostrar():

    stl.title("Causas de Muerte")
    
    df = cargar_causas()

    stl.dataframe(
        df,
        width="stretch",
        height=600
    ) 
    stl.write(f"en esta tabla se muestran las causas de muerte por capitulo así como su codigo de tres y de 4 digitos, puedes analizar la información a tu conveniencia.")

    stl.subheader("Análisis de causas de muerte")
    df_mortalidad = cargar_mortalidad()
    conteo_causas = (
        df_mortalidad["COD_MUERTE"]
        .value_counts()
        .reset_index()
    )
    conteo_causas.columns = [
        "Código de Causa de Muerte",
        "Cantidad de Fallecimientos"
    ]
    stl.dataframe(
        conteo_causas,
        width="stretch",
        height=600
    )