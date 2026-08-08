"""
Task 6: Weather App (API Integration)
Synent Technologies - Python Development Internship

Fetches real-time weather data for a city using the OpenWeatherMap API.

Setup:
1. Create a free account at https://openweathermap.org/api
2. Generate an API key
3. Replace API_KEY below OR set it as an environment variable:
   Windows:  set OPENWEATHER_API_KEY=your_key_here
   Mac/Linux: export OPENWEATHER_API_KEY=your_key_here
"""

import os
import requests

API_KEY = os.environ.get("OPENWEATHER_API_KEY", "YOUR_API_KEY_HERE")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city, api_key):
    """Fetch weather data for a given city."""
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",  # Celsius
    }

    response = requests.get(BASE_URL, params=params, timeout=10)

    if response.status_code == 200:
        return response.json()
    elif response.status_code == 401:
        raise ValueError("Invalid API key. Please check your OPENWEATHER_API_KEY.")
    elif response.status_code == 404:
        raise ValueError(f"City '{city}' not found. Check the spelling and try again.")
    else:
        raise ValueError(f"Error fetching weather data (status code {response.status_code}).")


def display_weather(data):
    """Print a formatted weather report."""
    city = data["name"]
    country = data["sys"]["country"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"].title()
    wind_speed = data["wind"]["speed"]

    print("\n" + "=" * 40)
    print(f"  Weather in {city}, {country}")
    print("=" * 40)
    print(f"  Condition     : {description}")
    print(f"  Temperature   : {temp}°C")
    print(f"  Feels Like    : {feels_like}°C")
    print(f"  Humidity      : {humidity}%")
    print(f"  Wind Speed    : {wind_speed} m/s")
    print("=" * 40)


def main():
    print("=" * 40)
    print("        WEATHER APP")
    print("=" * 40)

    if API_KEY == "YOUR_API_KEY_HERE":
        print("\n⚠ Please set your OpenWeatherMap API key")
        print("  (see instructions at the top of this file).\n")
        return

    while True:
        city = input("\nEnter city name (or 'quit' to exit): ").strip()

        if city.lower() == "quit":
            print("Goodbye!")
            break

        if not city:
            print("Please enter a valid city name.")
            continue

        try:
            data = get_weather(city, API_KEY)
            display_weather(data)
        except ValueError as e:
            print(f"\nError: {e}")
        except requests.exceptions.RequestException:
            print("\nError: Could not connect to the weather service. Check your internet connection.")


if __name__ == "__main__":
    main()
