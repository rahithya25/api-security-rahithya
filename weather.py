import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError("API_KEY not found. Please set it in the .env file.")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    params = {
        "q": city,
        "APPID": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        # Task 2 — Handle Rate Limiting & Errors
        if response.status_code == 200:
            data = response.json()
            return {
                "temperature": data["main"]["temp"],
                "weather": data["weather"][0]["description"]
            }

        elif response.status_code == 429:
            return {"error": "Rate limit exceeded. Please try again later."}

        elif response.status_code == 404:
            return {"error": "City not found. Please check the name."}

        else:
            return {"error": f"API error: {response.status_code}"}

    except requests.exceptions.RequestException:
        return {"error": "Network error. Please check your connection."}


if __name__ == "__main__":
    city = input("Enter city: ")

    # Task 3 — Privacy Protection
    # NOTE: We intentionally do NOT log the user's city input.
    # Logging location data may violate privacy principles such as
    # GDPR (General Data Protection Regulation), which treats location
    # data as personally identifiable information (PII).

    result = get_weather(city)

    if "error" in result:
        print(result["error"])
    else:
        print(f"Temperature: {result['temperature']}°C")
        print(f"Weather: {result['weather']}")