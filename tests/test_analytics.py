
from services.historical_data_service import get_historical_data

from analytics.pollution_analysis import (
    get_aqi_statistics,
    get_aqi_category_distribution,
    get_dominant_pollutants,
    get_highest_pollution_days,
    get_lowest_pollution_days,
    get_pollution_summary,
)


def main():
    print("=" * 55)
    print("ATMOSYNC - POLLUTION ANALYSIS ENGINE")
    print("=" * 55)

    df, report = get_historical_data()

    print("\n1. AQI STATISTICS")
    print(get_aqi_statistics(df))

    print("\n2. AQI CATEGORY DISTRIBUTION")
    print(get_aqi_category_distribution(df).to_string(index=False))

    print("\n3. DOMINANT POLLUTANTS")
    print(get_dominant_pollutants(df).to_string(index=False))

    print("\n4. HIGHEST POLLUTION DAYS")
    print(get_highest_pollution_days(df).to_string(index=False))

    print("\n5. LOWEST POLLUTION DAYS")
    print(get_lowest_pollution_days(df).to_string(index=False))

    print("\n6. CONSOLIDATED SUMMARY")
    summary = get_pollution_summary(df)
    print("Analysis sections:", list(summary.keys()))



if __name__ == "__main__":
    main()
