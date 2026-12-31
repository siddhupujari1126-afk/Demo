
from services.historical_data_service import get_historical_data

from analytics.trend_analysis import (
    get_daily_aqi_trend,
    get_monthly_aqi_trend,
    get_yearly_aqi_trend,
    get_month_over_month_change,
    get_year_over_year_change,
    get_7_day_rolling_average,
    get_30_day_rolling_average,
    get_best_and_worst_months,
)


def main():

    print("=" * 60)
    print("ATMOSYNC - TREND ANALYSIS ENGINE")
    print("=" * 60)

    df, report = get_historical_data()

    print("\n1. DAILY AQI TREND")
    print(get_daily_aqi_trend(df).head())

    print("\n2. MONTHLY AQI TREND")
    print(get_monthly_aqi_trend(df).tail(12))

    print("\n3. YEARLY AQI TREND")
    print(get_yearly_aqi_trend(df).to_string(index=False))

    print("\n4. MONTH-OVER-MONTH CHANGE")
    print(get_month_over_month_change(df).tail(12))

    print("\n5. YEAR-OVER-YEAR CHANGE")
    print(get_year_over_year_change(df).to_string(index=False))

    print("\n6. 7-DAY ROLLING AVERAGE")
    print(get_7_day_rolling_average(df).tail())

    print("\n7. 30-DAY ROLLING AVERAGE")
    print(get_30_day_rolling_average(df).tail())

    print("\n8. BEST AND WORST MONTHS")
    print(get_best_and_worst_months(df))



if __name__ == "__main__":
    main()
