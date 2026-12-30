import requests
import os # this is so that python can read .env
# from dotenv import load_dotenv # this is so that python can read .env

api_key = os.getenv("WeatherStack_API_key")

if api_key:
    print("API key is available!")
else:
    print("API key is NOT available!")