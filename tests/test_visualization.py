
from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data

from visualization.pollution_charts import (
    create_daily_aqi_chart,
    create_yearly_aqi_chart,
    create_monthly_aqi_chart,
    create_pollutant_distribution_chart,
    create_aqi_category_chart,
)


def main():
    print("Testing AtmoSync Visualizations...")

    df, _ = get_historical_data()
    df = normalize_historical_data(df)

    charts = {
        "Daily AQI": create_daily_aqi_chart(df),
        "Yearly AQI": create_yearly_aqi_chart(df),
        "Monthly AQI": create_monthly_aqi_chart(df),
        "Pollutant Distribution": create_pollutant_distribution_chart(df),
        "AQI Category": create_aqi_category_chart(df),
    }

    for name, chart in charts.items():
        print(f"{name}: Created successfully")

    print("\nAll visualization tests completed!")


if __name__ == "__main__":
    main()
