
APP_NAME = "AtmoSync"
APP_TAGLINE = "India Environmental Intelligence & Monitoring System"
APP_VERSION = "1.0.0"

DEFAULT_COUNTRY = "India"

POLLUTANTS = [
    "PM2.5",
    "PM10",
    "NO2",
    "SO2",
    "CO",
    "O3",
]

# CPCB National AQI categories
AQI_CATEGORIES = {
    "Good": (0, 50),
    "Satisfactory": (51, 100),
    "Moderate": (101, 200),
    "Poor": (201, 300),
    "Very Poor": (301, 400),
    "Severe": (401, 500),
}

AQI_COLORS = {
    "Good": "#3D980B",
    "Satisfactory": "#8ACC18",
    "Moderate": "#DAE41B",
    "Poor": "#E48D1B",
    "Very Poor": "#E4401B",
    "Severe": "#800000",
}

DEFAULT_MAP_CENTER = {
    "latitude": 22.9734,
    "longitude": 78.6569,
}

DEFAULT_ZOOM = 4.2
