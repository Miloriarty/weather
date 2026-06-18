import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")


def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "en"
    }

    try:
        response = requests.get(url, params=params, timeout=5)

        if response.status_code == 401:
            print("Invalid API key 401")
            return None

        if response.status_code == 404:
            print("City not found 404")
            return None

        response.raise_for_status()

        data = response.json()

        return {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "description": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"]
        }

    except requests.exceptions.Timeout:
        print("Request timed out")
        return None

    except requests.exceptions.RequestException as e:
        print(f"HTTP err: {e}")
        return None


def main():
    city = input("Enter city: ").strip()

    if not city:
        city = "Amsterdam"

    weather = get_weather(city)

    if not weather:
        print("Failed to retrieve weather data")
        return

    print(f"City: {weather['city']}")
    print(f"Temperature: {weather['temperature']} °C")
    print(f"Description: {weather['description']}")
    print(f"Humidity: {weather['humidity']}%")
    print(f"Wind: {weather['wind_speed']} m/s")


if __name__ == "__main__":
    main()