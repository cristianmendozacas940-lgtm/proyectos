# Análisis de Mortalidad en Colombia 2019

Aplicación de proyecto universitario para explorar y visualizar datos de mortalidad en Colombia durante 2019. La solución utiliza Python, Streamlit, Pandas y Plotly para crear un panel interactivo con métricas, tablas, análisis por sexo y causas de muerte.

---

## 🔍 Descripción del proyecto

Este proyecto es una aplicación web interactiva que permite explorar la mortalidad en Colombia para el año 2019. La plataforma ofrece:

- Visualización de la tabla completa de mortalidad.
- Análisis de causas de muerte y su distribución.
- Comparación de fallecimientos por sexo.
- Métricas clave e indicadores de rendimiento (KPIs).
- Filtros dinámicos para navegar los datos.

La aplicación está desarrollada en Streamlit y puede desplegarse fácilmente en Azure App Service.

---

## 🧰 Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- Plotly
- Azure App Service
- Pillow
- OpenPyXL

---

## 🚀 Características principales

- Dashboard interactivo con navegación lateral.
- Tabla de mortalidad con ordenamiento dinámico.
- Métricas clave: total de fallecimientos, sexo con más casos y causa de muerte más frecuente.
- Análisis por sexo con gráficos y tablas detalladas.
- Análisis de causas de muerte con recuentos por código.
- Filtros dinámicos para explorar datos por sexo y columnas.

---

## 📁 Estructura del proyecto

- `inicio.py` - Archivo principal de Streamlit.
- `datos.py` - Funciones para cargar y limpiar datos.
- `paginas/` - Módulos de la aplicación web:
  - `pagina_inicio.py`
  - `tabla_mortalidad.py`
  - `causas_muerte.py`
  - `analisis_sexo.py`
- `recursos/` - Archivos de datos Excel utilizados en el análisis.
- `imagen/` - Activos gráficos e íconos.

---

## ✅ Requisitos

- Python 3.10 o superior
- Conexión a Internet para instalar dependencias

---

## 💾 Instalación

1. Clona el repositorio:

```bash
git clone https://github.com/tu-usuario/tu-repo.git
cd tu-repo
```

2. Crea y activa un entorno virtual:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Instala las dependencias:

```bash
pip install streamlit pandas plotly pillow openpyxl
```

> Si cuentas con `requirements.txt`, usa:
>
> ```bash
> pip install -r requirements.txt
> ```

---

## ▶️ Cómo ejecutar

Ejecuta la aplicación Streamlit desde la carpeta raíz:

```bash
streamlit run inicio.py
```

Luego abre el navegador en la URL que indique Streamlit, típicamente `http://localhost:8501`.

---

## ☁️ Despliegue en Azure App Service

Para desplegar esta aplicación en Azure App Service sigue estos pasos básicos:

1. Crea un App Service de Python en el portal de Azure.
2. Configura el repositorio GitHub o sube el código directamente al App Service.
3. Establece el comando de arranque a:

```bash
streamlit run inicio.py --server.port 80 --server.address 0.0.0.0
```

4. Asegúrate de incluir las dependencias en `requirements.txt`.
5. Configura la variable de entorno `PORT` si es necesario.
6. Publica la aplicación y comprueba que el servicio se inicia correctamente.

> Nota: Si utilizas Azure App Service con GitHub Actions, agrega un flujo de trabajo que instale dependencias y ejecute el comando de inicio.

---

## 🖼️ Capturas de pantalla

> Reemplaza estas rutas con tus propias imágenes si deseas mostrar ejemplos reales.

- `imagen/1.png` - Logo o captura del inicio.
- `imagen/dashboard.png` - Vista del panel principal.
- `imagen/tabla_mortalidad.png` - Tabla de mortalidad.
- `imagen/analisis_sexo.png` - Análisis por sexo.

---

## 👥 Equipo

- Nombre del estudiante 1
- Nombre del estudiante 2
- Nombre del estudiante 3

> Reemplaza con los nombres reales del equipo del proyecto.

---

## 📌 Notas adicionales

- El análisis está basado en datos de mortalidad de Colombia para 2019.
- La aplicación es ideal para presentaciones académicas, visualización de datos y exploración de insights epidemiológicos.
- Se recomienda mantener los archivos de datos en la carpeta `recursos/`.
