
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

# Data directories
DATA_DIR = BASE_DIR / "data"

HISTORICAL_DATA_DIR = DATA_DIR / "historical"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
CACHE_DATA_DIR = DATA_DIR / "cache"
REFERENCE_DATA_DIR = DATA_DIR / "reference"

# Main historical dataset
HISTORICAL_DATA_PATH = (
    REFERENCE_DATA_DIR / "India_Air_Pollution.csv"
)

# Reference dataset
REFERENCE_DATA_PATH = HISTORICAL_DATA_PATH

# Assets
ASSETS_DIR = BASE_DIR / "assets"
CSS_PATH = ASSETS_DIR / "styles" / "custom.css"
LOGO_PATH = ASSETS_DIR / "images" / "logo.png"

# API credentials
GOOGLE_AQI_API_KEY = os.getenv("GOOGLE_AQI_API_KEY")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
OPENAQ_API_KEY = os.getenv("OPENAQ_API_KEY")

# Application settings
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
CACHE_TTL = 600
