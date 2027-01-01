
from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data

from visualization.weather_charts import (
    create_temperature_trend,
    create_rainfall_trend,
    create_humidity_trend,
    create_weather_aqi_scatter,
    create_weather_correlation_heatmap,
)


def main():
    print("AtmoSync Weather Visualization Test Started!")

    df, _ = get_historical_data()
    df = normalize_historical_data(df)

    charts = {
        "Temperature Trend": create_temperature_trend(df),
        "Rainfall Trend": create_rainfall_trend(df),
        "Humidity Trend": create_humidity_trend(df),
        "Temperature vs AQI": create_weather_aqi_scatter(df),
        "Weather Correlation Heatmap": create_weather_correlation_heatmap(df),
    }

    for name, chart in charts.items():
        print(f"{name}: Created successfully")

    print("\nAll weather visualization tests completed!")


if __name__ == "__main__":
    main()
