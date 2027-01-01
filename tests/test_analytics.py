
from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data

from analytics.pollution_analysis import (
    get_aqi_summary,
    get_aqi_category_distribution,
    get_yearly_aqi_trend,
    get_monthly_aqi_trend,
    get_daily_aqi_trend,
    get_main_pollutant_distribution,
)


def main():
    print("AtmoSync AQI Analytics Test Started!")

    df, _ = get_historical_data()
    df = normalize_historical_data(df)

    print("\n1. AQI SUMMARY")
    print(get_aqi_summary(df))

    print("\n2. AQI CATEGORY DISTRIBUTION")
    print(get_aqi_category_distribution(df))

    print("\n3. YEARLY AQI TREND")
    print(get_yearly_aqi_trend(df))

    print("\n4. MONTHLY AQI TREND")
    print(get_monthly_aqi_trend(df))

    print("\n5. DAILY AQI TREND")
    print(get_daily_aqi_trend(df).head())

    print("\n6. MAIN POLLUTANT DISTRIBUTION")
    print(get_main_pollutant_distribution(df))

    print("\nAQI ANALYTICS TEST COMPLETED!")


if __name__ == "__main__":
    main()
