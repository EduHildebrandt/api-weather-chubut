# 🌦️ Chubut Weather API Pipeline

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Pandas](https://img.shields.io/badge/pandas-2.0+-purple.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

Este es un pipeline de **ETL (Extract, Transform, Load)** profesional diseñado para recolectar datos climáticos en tiempo real de las principales ciudades de la provincia de Chubut, Argentina, utilizando la API de **Weatherstack**.

## 🚀 Características

- **Extracción Robusta:** Sistema de reintentos con *exponential backoff* para manejar fallos de red.
- **Transformación Inteligente:** Limpieza de datos con Pandas, optimización de memoria mediante tipos categóricos y Feature Engineering.
- **Calidad de Datos (QA):** Validaciones automáticas de rangos de temperatura y consistencia de datos.
- **Almacenamiento Dual:** Exportación automática a formatos `CSV` (legible) y `Parquet` (optimizado para analítica).
- **Configuración Dinámica:** Gestión de ciudades mediante archivos JSON y credenciales vía variables de entorno (`.env`).

## 🛠️ Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/tu-usuario/weather-chubut-pipeline.git](https://github.com/tu-usuario/weather-chubut-pipeline.git)
   cd weather-chubut-pipeline