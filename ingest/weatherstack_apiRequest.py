import requests
import os # this is so that python can read .env
from dotenv import load_dotenv # this is so that python can read .env, but just like load_dotenv() this is not needed atm

# Load environment variables from .env
load_dotenv() # this isnt currently necesary as it seems vscode is set up to read the env file, otherwise this would be neeeded

api_key = os.getenv("WeatherStack_API_key")
url = "https://api.apilayer.net/weatherstack/current"
params = {
    "access_key": api_key,
    "query": "Trevignano Romano, Italy"
}

# def fetch_data():
#     print("1__Fetching data from WeatherStack API...")
#     try:
#         response = requests.get(url, params=params)
#         response.raise_for_status()
#         print("2__API response received successfully.")
#         print(response.json()) # this is temporary so that i can build mocker
#         return response.json()
#     except requests.exceptions.RequestException as e:
#         print (f"!!! Error: {e}")
#         raise

# fetch_data()


def mock_fetch_data():
    return {'request': {'type': 'City', 'query': 'Trevignano Romano, Italy', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'Trevignano Romano', 'country': 'Italy', 'region': 'Lazio', 'lat': '42.150', 'lon': '12.250', 'timezone_id': 'Europe/Rome', 'localtime': '2026-12-30 13:07', 'localtime_epoch': 1798636020, 'utc_offset': '1.0'}, 'current': {'observation_time': '12:07 PM', 'temperature': 11, 'weather_code': 176, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0009_light_rain_showers.png'], 'weather_descriptions': ['Patchy rain nearby'], 'astro': {'sunrise': '07:39 AM', 'sunset': '04:48 PM', 'moonrise': 'No moonrise', 'moonset': '11:28 AM', 'moon_phase': 'Last Quarter', 'moon_illumination': 58}, 'air_quality': {'co': '207', 'no2': '10.7', 'o3': '60', 'so2': '0.7', 'pm2_5': '11.4', 'pm10': '15.1', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 12, 'wind_degree': 144, 'wind_dir': 'SE', 'pressure': 1023, 'precip': 0, 'humidity': 81, 'cloudcover': 100, 'feelslike': 9, 'uv_index': 1, 'visibility': 10, 'is_day': 'yes'}}

mock_fetch_data()