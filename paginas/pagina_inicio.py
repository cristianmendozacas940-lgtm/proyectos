import streamlit as stl

def mostrar():

    stl.title("Bienvenido a la aplicación de análisis de mortalidad")

    stl.markdown(
        """
        Esta aplicación permite explorar y analizar datos relacionados con la mortalidad. 
        Utiliza un conjunto de datos que contiene información sobre fallecimientos, causas de muerte, sexo, entre otros aspectos.
        
        Navega por las diferentes secciones utilizando el menú lateral para descubrir insights interesantes sobre la mortalidad.
        """
    )

    stl.subheader(f"¿Qué puedes hacer en esta aplicación?")

    stl.write(f"- **Tabla Mortalidad**: Explora la tabla completa de mortalidad, ordena por diferentes columnas y analiza los datos.")
    stl.write(f"- **Causas de Muerte**: Visualiza las principales causas de muerte y su distribución en el conjunto de datos.")
    stl.write(f"- **Análisis por Sexo**: Analiza la distribución de fallecimientos por sexo y descubre insights relacionados con esta variable.")
    stl.write(f"- **Próximamente**: Se agregarán nuevas funcionalidades y análisis en futuras actualizaciones de la aplicación.")
    stl.write(f"puedes usar la barra lateras para dezplasarte por las diferentes secciones de la aplicación.")

