import requests
import logging
import time
from requests.exceptions import RequestException, Timeout, HTTPError
from src.config import Config

logger = logging.getLogger(__name__)

def fetch_city_weather(city_name):
    params = {
        'access_key': Config.API_KEY,
        'query': f"{city_name}, Argentina"
    }
    response = requests.get(Config.BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()
    
    if "error" in data:
        raise RequestException(f"API Error: {data['error'].get('info')}")
    return data

def extract_weather_data(cities, max_retries=3, backoff_factor=2.0):
    all_data = []
    for city in cities:
        for attempt in range(max_retries):
            try:
                logger.info(f"Extrayendo {city} (Intento {attempt+1})")
                data = fetch_city_weather(city)
                combined = {**data.get('location', {}), **data.get('current', {})}
                all_data.append(combined)
                break
            except (Timeout, HTTPError, RequestException) as e:
                if attempt == max_retries - 1:
                    logger.error(f"Fallo definitivo en {city}: {e}")
                else:
                    time.sleep(backoff_factor ** attempt)
    return all_data