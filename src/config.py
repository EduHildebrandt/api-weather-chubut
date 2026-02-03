import os
import json
from dotenv import load_dotenv

load_dotenv()

class Config:
    API_KEY = os.getenv("WEATHERSTACK_API_KEY")
    BASE_URL = "http://api.weatherstack.com/current"
    
    CITIES_FILE = "data/cities.json"
    OUTPUT_DIR = os.getenv("OUTPUT_PATH", "./output/")
    FILE_NAME = "clima_chubut"
    LOG_FILE = "pipeline.log"
    
    # QA Thresholds
    TEMP_MIN = -35
    TEMP_MAX = 50

    @classmethod
    def get_cities(cls):
        try:
            with open(cls.CITIES_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get("cities", [])
        except FileNotFoundError:
            return []