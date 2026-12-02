import os
import requests

def get_weather(city):
    key = os.getenv("WEATHER_API_KEY")

    if not key:
        return {"error": "Add WEATHER_API_KEY to your .env file."}

    try:
        r = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={
                "q": city,
                "appid": key,
                "units": "metric"
            },
            timeout=10
        )

        print("Status code:", r.status_code)
        print("API response:", r.text)

        if r.status_code != 200:
            return {"error": f"Weather API error: {r.status_code} - {r.json().get('message', 'Unknown error')}"}

        d = r.json()

        return {
            "city": d.get("name", city),
            "temperature": d["main"]["temp"],
            "humidity": d["main"]["humidity"],
            "description": d["weather"][0]["description"].title(),
            "wind": d.get("wind", {}).get("speed", "N/A")
        }

    except requests.RequestException as exc:
        print("Request error:", exc)
        return {"error": "Weather service is unavailable. Try again later."}