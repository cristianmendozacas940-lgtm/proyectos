import streamlit as stl
import PIL.Image as Image

from paginas import pagina_inicio, tabla_mortalidad, causas_muerte, analisis_sexo

def main():
        logo=Image.open("imagen/1.png")
        stl.set_page_config(page_title="Mortandad", page_icon=logo, layout="wide")

pagina = stl.sidebar.selectbox(
    "Navegación",
    [
        "Inicio",
        "Tabla Mortalidad",
        "Causas de Muerte",
        "Análisis por Sexo",
    ]
)

if pagina == "Inicio":
    pagina_inicio.mostrar()

elif pagina == "Tabla Mortalidad":
    tabla_mortalidad.mostrar()

elif pagina == "Causas de Muerte":
    causas_muerte.mostrar()

elif pagina == "Análisis por Sexo":
    analisis_sexo.mostrar()


main()