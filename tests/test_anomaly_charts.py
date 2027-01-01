
import pandas as pd

from visualization.anomaly_charts import (
    create_aqi_anomaly_chart,
    create_weather_anomaly_chart,
    create_anomaly_distribution_chart,
)


def test_anomaly_charts():
    aqi_df = pd.DataFrame({
        "date": pd.date_range("2025-01-01", periods=5),
        "AQI": [50, 55, 60, 250, 65],
        "AQI_category": [
            "Satisfactory", "Satisfactory", "Moderate",
            "Poor", "Moderate"
        ],
        "AQI_main_pollutant": [
            "PM10", "PM10", "PM2.5", "PM2.5", "PM10"
        ],
        "anomaly": [
            "Normal", "Normal", "Normal", "Anomaly", "Normal"
        ],
    })

    weather_df = pd.DataFrame({
        "date": pd.date_range("2025-01-01", periods=3),
        "anomaly_value": [25, 80, 26],
        "anomaly_variable": [
            "temp_mean_C", "temp_mean_C", "temp_mean_C"
        ],
        "lower_bound": [20, 20, 20],
        "upper_bound": [35, 35, 35],
    })

    distribution_df = pd.DataFrame({
        "anomaly_variable": [
            "AQI", "temp_mean_C", "rainfall_mm"
        ],
        "anomaly_count": [5, 3, 2],
    })

    assert create_aqi_anomaly_chart(aqi_df) is not None
    assert create_weather_anomaly_chart(weather_df) is not None
    assert create_anomaly_distribution_chart(distribution_df) is not None

    print("All anomaly visualization tests passed!")


if __name__ == "__main__":
    test_anomaly_charts()
