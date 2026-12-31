
import requests
from config.settings import GOOGLE_AQI_API_KEY

GOOGLE_AQI_URL = (
    "https://airquality.googleapis.com/v1/currentConditions:lookup"
)


def get_current_aqi(latitude: float, longitude: float):

    if not GOOGLE_AQI_API_KEY:
        raise ValueError(
            "Google AQI API key is missing. Check your .env file."
        )

    payload = {
        "location": {
            "latitude": latitude,
            "longitude": longitude
        }
    }

    headers = {
        "Content-Type": "application/json"
    }

    params = {
        "key": GOOGLE_AQI_API_KEY
    }

    response = requests.post(
        GOOGLE_AQI_URL,
        params=params,
        headers=headers,
        json=payload,
        timeout=30
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"Google AQI API Error {response.status_code}: "
            f"{response.text}"
        )

    return response.json()
