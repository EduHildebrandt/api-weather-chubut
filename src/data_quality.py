import logging
from src.config import Config

logger = logging.getLogger(__name__)

def validate_data(df):
    if df.empty:
        logger.error("QA: DataFrame vacío.")
        return False
    
    # Validar rangos
    outliers = df[(df['temperature'] < Config.TEMP_MIN) | (df['temperature'] > Config.TEMP_MAX)]
    if not outliers.empty:
        logger.warning(f"QA: Temperaturas anómalas detectadas en: {outliers['name'].tolist()}")
        return False

    logger.info("QA: Validación exitosa.")
    return True