
from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data

from analytics.seasonal_analysis import (
    get_seasonal_analysis,
    get_seasonal_pollutant_distribution,
    get_seasonal_aqi_category_distribution,
)


def main():
    print("AtmoSync Seasonal Analysis Test Started!")

    df, _ = get_historical_data()
    df = normalize_historical_data(df)

    print("\nSEASONAL SUMMARY")
    print(get_seasonal_analysis(df))

    print("\nSEASONAL POLLUTANT DISTRIBUTION")
    print(get_seasonal_pollutant_distribution(df))

    print("\nSEASONAL AQI CATEGORY DISTRIBUTION")
    print(get_seasonal_aqi_category_distribution(df))

    print("\nSEASONAL ANALYSIS COMPLETED!")


if __name__ == "__main__":
    main()
