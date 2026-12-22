import openmeteo_requests
import requests_cache
import os

from retry_requests import retry

cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)

skript_ordner = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(skript_ordner, '..', '..', '.env')

WEATHER_API = ''
GEOCODING_API = ''

if os.path.exists(path):
    with open(path, "r", encoding="utf-8") as file:
        for row in file:
            if "WEATHER_API=" in row:
                WEATHER_API = row.split("=")[1].strip()
            if "GEOCODING_API=" in row:
                GEOCODING_API = row.split("=")[1].strip()

params = {
    "name": "Pforzheim",
    "count": 1,
    "language": "de",
    "format": "json"
}

response = openmeteo.weather_api(GEOCODING_API, params=params)
daten = response.json()