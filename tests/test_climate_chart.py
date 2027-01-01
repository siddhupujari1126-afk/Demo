
from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data

from analytics.seasonal_analysis import (
    get_seasonal_analysis,
    get_seasonal_pollutant_distribution,
)

from visualization.climate_charts import (
    create_seasonal_aqi_chart,
    create_seasonal_temperature_chart,
    create_seasonal_rainfall_chart,
    create_seasonal_humidity_chart,
    create_seasonal_pollutant_chart,
)


def main():
    print("AtmoSync Seasonal Visualization Test Started!")

    df, _ = get_historical_data()
    df = normalize_historical_data(df)

    seasonal = get_seasonal_analysis(df)
    pollutants = get_seasonal_pollutant_distribution(df)

    charts = {
        "Seasonal AQI": create_seasonal_aqi_chart(seasonal),
        "Seasonal Temperature": create_seasonal_temperature_chart(seasonal),
        "Seasonal Rainfall": create_seasonal_rainfall_chart(seasonal),
        "Seasonal Humidity": create_seasonal_humidity_chart(seasonal),
        "Seasonal Pollutants": create_seasonal_pollutant_chart(pollutants),
    }

    for name in charts:
        print(f"{name}: Created successfully")

    print("\nAll seasonal visualization tests completed!")


if __name__ == "__main__":
    main()
