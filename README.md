# Techelectro
# 📊 TechElectro: End-to-End Data Analytics Pipeline

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2C2D72?style=for-the-badge&logo=pandas&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-005C84?style=for-the-badge&logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

## 📝 Descripción del Proyecto
Este proyecto simula un entorno de datos real para la empresa **TechElectro**. El objetivo principal fue diseñar y ejecutar un pipeline de datos completo (ETL/ELT) para procesar más de 50.000 registros comerciales inconsistentes, modelarlos en una base de datos relacional y desarrollar un dashboard ejecutivo para la toma de decisiones estratégicas.

## 🏗️ Arquitectura y Fases del Proyecto

### 1. Extracción y Transformación (Python / Pandas)
Se procesó un dataset de ventas con múltiples inconsistencias (nulos, errores tipográficos, formatos de fecha mixtos, valores ilógicos).
* **Limpieza de Datos:** Eliminación de registros nulos críticos.
* **Manipulación de Strings:** Uso de Expresiones Regulares (Regex) para limpieza de precios y estandarización de categorías.
* **Filtros Lógicos:** Funciones Lambda para el tratamiento de valores atípicos en cantidades y edades.
* **Estandarización Temporal:** Conversión de formatos de fecha inconsistentes a `datetime`.

### 2. Modelado de Base de Datos (MySQL)
Los datos limpios fueron cargados en un motor relacional para asegurar la integridad, trazabilidad y calidad del dato.
* Creación de la base de datos `TechElectro`.
* Definición de la tabla `Ventas` con los tipos de datos correctos (`INT`, `DECIMAL`, `VARCHAR`, `DATE`).
* Ejecución de consultas exploratorias y de agrupación (Ingresos totales, ventas por categoría, análisis temporal).

### 3. Business Intelligence (Power BI)
*(En desarrollo)* Conexión directa a la base de datos MySQL para la creación de un modelo semántico y visualización.
* Desarrollo de métricas con lenguaje **DAX** (Margen de Ganancia, Crecimiento MoM).
* Creación de tableros de control ejecutivos interactivos.

## 📂 Estructura del Repositorio
* `generador.py`: Script para la creación del dataset sucio original.
* `etl_techelectro.py`: Script principal con el pipeline de limpieza y transformación en Pandas.
* `ventas_limpias_techelectro.csv`: Dataset resultante listo para producción.
* `consultas_techelectro.sql`: Script con la creación de tablas y análisis exploratorio en SQL.

## 👨‍💻 Autor
**Gastón Szylak**
* **Rol:** Data Analyst | Business Analyst
* **LinkedIn:** [linkedin.com/in/gastonszylak](https://www.linkedin.com/in/gastonszylak)
* **GitHub:** [github.com/gastonszylak](https://github.com/gastonszylak)
