import requests
from config import WEATHER_API_KEY

DEFAULT_CITY = "Hyderabad"

def get_weather(city: str = DEFAULT_CITY) -> str:
    """Fetch current weather for a city."""
    if not WEATHER_API_KEY or WEATHER_API_KEY == "your_openweather_key_here":
        return "⚠ Weather API key not set. Add OPENWEATHER_API_KEY to your .env file."

    try:
        url = f"http://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "appid": WEATHER_API_KEY, "units": "metric"}
        response = requests.get(url, params=params, timeout=5)
        data = response.json()

        if response.status_code == 200:
            temp = data['main']['temp']
            feels = data['main']['feels_like']
            desc = data['weather'][0]['description'].capitalize()
            humidity = data['main']['humidity']
            return (f"🌤 Weather in {city}: {desc}\n"
                    f"🌡 Temperature: {temp}°C (feels like {feels}°C)\n"
                    f"💧 Humidity: {humidity}%")
        else:
            return f"Could not get weather for {city}. Check your API key."
    except Exception as e:
        return f"Weather fetch error: {str(e)}"
