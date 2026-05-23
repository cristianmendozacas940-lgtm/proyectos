import pandas as pd
import streamlit as stl

@stl.cache_data
def cargar_mortalidad():

    df = pd.read_excel(
        'recursos/Anexo1.NoFetal2019_CE_15-03-23 (1).xlsx'
    )

    df["SEXO"] = df["SEXO"].replace({1: "Masculino", 2: "Femenino"})
  
    df = df.loc[:, ~df.columns.astype(str).str.contains("^Unnamed")]
    df = df.dropna(how="all")
    df = df[df["SEXO"].isin(["Masculino", "Femenino"])]
    

    return df


@stl.cache_data
def cargar_davipola():

    df = pd.read_excel(
        'recursos/Divipola_CE_.xlsx'
    )

    df = df.loc[:, ~df.columns.astype(str).str.contains("^Unnamed")]
    df = df.dropna(how="all")

    return df


@stl.cache_data
def cargar_causas():

    df = pd.read_excel(
        "recursos/Anexo2.CodigosDeMuerte_CE_15-03-23.xlsx"
    )

    df = df.iloc[7:].reset_index(drop=True)
    return df