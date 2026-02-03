import os
import logging
import pandas as pd

logger = logging.getLogger(__name__)

def load_to_storage(df, base_filename):
    os.makedirs(os.path.dirname(base_filename), exist_ok=True)
    try:
        df.to_csv(f"{base_filename}.csv", index=False)
        df.to_parquet(f"{base_filename}.parquet", index=False)
        logger.info(f"Archivos guardados en {base_filename}")
    except Exception as e:
        logger.error(f"Error al cargar datos: {e}")
        raise