
from services.historical_data_service import get_historical_data

from analytics.seasonal_analysis import (
    prepare_seasonal_data,
    get_seasonal_aqi_summary,
    get_yearly_seasonal_trends,
    get_seasonal_category_distribution,
    get_seasonal_weather_summary,
    get_seasonal_pollutant_distribution,
    get_best_and_worst_seasons,
    get_seasonal_summary,
)


def main():

    print("=" * 60)
    print("ATMOSYNC - SEASONAL ANALYSIS ENGINE")
    print("=" * 60)

    df, report = get_historical_data()

    print("\n1. SEASONAL DATA PREVIEW")
    seasonal_df = prepare_seasonal_data(df)
    print(
        seasonal_df[
            ["date", "AQI", "season", "season_year"]
        ].head(10).to_string(index=False)
    )

    print("\n2. SEASONAL AQI SUMMARY")
    print(get_seasonal_aqi_summary(df).to_string(index=False))

    print("\n3. YEARLY SEASONAL TRENDS")
    print(get_yearly_seasonal_trends(df).tail(20).to_string(index=False))

    print("\n4. SEASONAL CATEGORY DISTRIBUTION")
    print(
        get_seasonal_category_distribution(df)
        .to_string(index=False)
    )

    print("\n5. SEASONAL WEATHER SUMMARY")
    print(get_seasonal_weather_summary(df).to_string(index=False))

    print("\n6. SEASONAL POLLUTANT DISTRIBUTION")
    print(
        get_seasonal_pollutant_distribution(df)
        .to_string(index=False)
    )

    print("\n7. CLEANEST AND MOST POLLUTED SEASONS")
    print(get_best_and_worst_seasons(df))

    print("\n8. COMPLETE SEASONAL SUMMARY")
    summary = get_seasonal_summary(df)
    print("Analysis sections:", list(summary.keys()))



if __name__ == "__main__":
    main()
