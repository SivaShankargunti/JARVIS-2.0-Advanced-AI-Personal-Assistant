import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
PICOVOICE_KEY = os.getenv("PICOVOICE_ACCESS_KEY", "")
WEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
