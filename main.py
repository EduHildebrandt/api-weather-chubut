import logging
import os
from src.config import Config
from src.extraction import extract_weather_data
from src.transformation import transform_data
from src.data_quality import validate_data
from src.loading import load_to_storage

# Configuración de Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(Config.LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def run_pipeline():
    logger.info("--- Iniciando Pipeline Meteorológico Chubut ---")
    
    # 1. Extraction
    cities = Config.get_cities()
    raw_data = extract_weather_data(cities)
    
    if not raw_data:
        logger.error("No se obtuvieron datos. Abortando pipeline.")
        return

    # 2. Transformation
    df_clean = transform_data(raw_data)
    
    # 3. Data Quality
    if validate_data(df_clean):
        # 4. Loading
        full_path = os.path.join(Config.OUTPUT_DIR, Config.FILE_NAME)
        load_to_storage(df_clean, full_path)
        logger.info("--- Pipeline finalizado exitosamente ---")
    else:
        logger.error("Fallo de calidad de datos. No se guardaron los archivos.")

if __name__ == "__main__":
    run_pipeline()