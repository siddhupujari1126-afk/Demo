import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from services.google_aqi_service import get_current_aqi


def main():
    print("Testing Google Air Quality API...")

    try:
        result = get_current_aqi(
            latitude=18.5204,
            longitude=73.8567
        )

        print("API connection successful!")
        print(result)

    except Exception as error:
        print("API connection failed:")
        print(error)


if __name__ == "__main__":
    main()
