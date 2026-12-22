import os

import openmeteo_requests
import pandas as pd
import requests
import requests_cache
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

def get_coordinates(city: str, count: int = 10, language: str = 'de', format: str = 'json'):
    params = {
        "name": city,
        "count": count,
        "language": language,
        "format": format
    }
    response = requests.get(GEOCODING_API, params=params).json()

    if "results" in response:
        ort = response["results"][0]
        return ort['latitude'], ort['longitude']

    return None

def get_weather(
    latitude: float,
    longitude: float,
    temperature: str = 'temperature_2m',
    start_date: str = '2026-12-12',
    end_date: str = '2026-12-22',
):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": temperature,
        "start_date": start_date,
        "end_date": end_date
    }
    responses = openmeteo.weather_api(WEATHER_API, params=params)

    # Process first location. Add a for-loop for multiple locations or weather models
    response = responses[0]
    print(f"Coordinates: {abs(response.Latitude())}°{'S' if response.Latitude() < 0 else 'N'} {abs(response.Longitude())}°{'W' if response.Longitude() < 0 else 'E'}")
    print(f"Elevation: {response.Elevation()} m asl")
    print(f"Timezone difference to GMT+0: {response.UtcOffsetSeconds()}s")

    # Process hourly data. The order of variables needs to be the same as requested.
    hourly = response.Hourly()
    hourly_temperature_2m = hourly.Variables(0).ValuesAsNumpy()

    hourly_data = {
        "date": pd.date_range(
            start = pd.to_datetime(hourly.Time(), unit = "s", utc = True),
            end =  pd.to_datetime(hourly.TimeEnd(), unit = "s", utc = True),
            freq = pd.Timedelta(seconds = hourly.Interval()),
            inclusive = "left"
        )
    }

    hourly_data["hourly"] = hourly_temperature_2m

    print(hourly_temperature_2m)