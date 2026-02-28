import os
import requests
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

@tool
def get_weather(city: str) -> str:
    """
    Use this tool to get current weather information for a given city.
    Example input: "Chennai"
    """
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code != 200:
            return f"Error fetching weather: {data}"

        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"]

        return f"The current temperature in {city} is {temperature}°C with {description}."
    
    except Exception as e:
        return f"Error: {str(e)}"