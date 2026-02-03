import pandas as pd
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

def transform_data(raw_data_list):
    logger.info("Transformando datos...")
    df = pd.DataFrame(raw_data_list)
    
    if df.empty: return df

    # Limpiar descripciones
    if 'weather_descriptions' in df.columns:
        df['weather_desc'] = df['weather_descriptions'].apply(lambda x: x[0] if isinstance(x, list) else x)

    # Tipado y Limpieza
    cols_numeric = ['temperature', 'humidity', 'wind_speed']
    for col in cols_numeric:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Feature Engineering
    df['is_freezing'] = df['temperature'] <= 0
    df['processed_at'] = datetime.now()
    
    # Optimización
    df['name'] = df['name'].astype('category')
    
    # Normalizar columnas
    df.columns = [col.lower().replace(" ", "_") for col in df.columns]
    
    return df