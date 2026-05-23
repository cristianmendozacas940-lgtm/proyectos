import streamlit as stl
from datos import cargar_mortalidad

def mostrar():

    stl.title("Mortalidad")

    df = cargar_mortalidad()

    sexo = stl.sidebar.multiselect(
        "Seleccione sexo",
        df["SEXO"].dropna().unique()
    )

    total_fallecimientos = len(df)

    sexo_mayor = (
        df["SEXO"]
        .value_counts()
        .idxmax()
    )

    cantidad_sexo_mayor = (
        df["SEXO"]
        .value_counts()
        .max()
    )

    causa_mayor = (
        df["COD_MUERTE"]
        .value_counts()
        .idxmax()
    )

    cantidad_causa = (
        df["COD_MUERTE"]
        .value_counts()
        .max()
    )

    col1, col2, col3 = stl.columns(3)

    with col1:
        stl.metric(
            "Total Fallecimientos",
            total_fallecimientos
        )

    with col2:
        stl.metric(
            "Sexo con más casos",
            f"{sexo_mayor} ({cantidad_sexo_mayor})"
        )

    with col3:
        stl.metric(
            "Causa más frecuente",
            f"{causa_mayor} ({cantidad_causa})"
        )


    columna = stl.selectbox(
        "Ordenar por:",
        df.columns.tolist()
    )

    orden = stl.radio(
        "Tipo de orden",
        ["Menor a Mayor", "Mayor a Menor"]
    )

    if orden == "Menor a Mayor":
        df = df.sort_values(
            by=columna,
            ascending=True
        )
    else:
        df = df.sort_values(
            by=columna,
            ascending=False
        )

    stl.write(f"Total de registros: {len(df):,}")

    # Mostrar tabla
    stl.dataframe(
        df,
        width="stretch",
        height=600
    )

    stl.write(f"en esta tabla se muestra la información completa de mortalidad, puedes ordenar por cualquier columna y analizar los datos a tu conveniencia.")

   