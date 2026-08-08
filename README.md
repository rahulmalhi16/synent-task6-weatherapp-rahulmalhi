# Task 6: Weather App (API Integration)

**Synent Technologies – Python Development Internship**
**Level:** Intermediate

## Objective
Fetch and display real-time weather data for any city using a public weather API.

## Features
- Input any city name to get live weather data
- Displays temperature, "feels like" temperature, humidity, wind speed, and condition
- Handles invalid city names and API errors gracefully
- Loop to check multiple cities in one session

## Setup
1. Create a free account at [OpenWeatherMap](https://openweathermap.org/api)
2. Generate an API key (takes a few minutes to activate after signup)
3. Set it as an environment variable:
   ```bash
   # Mac/Linux
   export OPENWEATHER_API_KEY=your_key_here

   # Windows (cmd)
   set OPENWEATHER_API_KEY=your_key_here
   ```
   Or directly replace `API_KEY` in `weather_app.py`.

## Install Dependencies
```bash
pip install requests
```

## How to Run
```bash
python weather_app.py
```

## Example Output
```
========================================
  Weather in Karachi, PK
========================================
  Condition     : Clear Sky
  Temperature   : 33°C
  Feels Like    : 37°C
  Humidity      : 60%
  Wind Speed    : 4.1 m/s
========================================
```

## Tech Used
- Python 3
- `requests` library
- OpenWeatherMap REST API

## Author
Rahul Malhi
