import requests


def get_weather(city="Dhaka"):
    try:
        # 1. Convert city name to latitude & longitude
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_res = requests.get(geo_url, params={"name": city, "count": 1}, timeout=6)
        geo_data = geo_res.json()

        if "results" not in geo_data or not geo_data["results"]:
            return f"Sorry, I couldn't find weather data for {city}."

        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]
        resolved_name = geo_data["results"][0]["name"]

        # 2. Fetch current weather
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
        }
        res = requests.get(weather_url, params=weather_params, timeout=6)
        data = res.json()["current"]

        temp = data["temperature_2m"]
        humidity = data["relative_humidity_2m"]
        wind = data["wind_speed_10m"]
        condition = map_weather_code(data["weather_code"])

        return f"{resolved_name}: {temp}°C, {condition}. Humidity: {humidity}%, Wind: {wind} km/h."

    except requests.RequestException:
        return "Network error. Could not fetch the weather right now."


def map_weather_code(code):
    codes = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Foggy",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        80: "Rain showers",
        95: "Thunderstorm"
    }
    return codes.get(code, "Unknown conditions")