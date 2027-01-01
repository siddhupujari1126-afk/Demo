
import pandas as pd

from analytics.anomaly_detection import (
    detect_iqr_anomalies,
    detect_aqi_anomalies,
    detect_weather_anomalies,
    get_anomaly_summary,
)


def test_iqr_detection():
    df = pd.DataFrame({
        "AQI": [50, 52, 48, 51, 49, 500]
    })

    result = detect_iqr_anomalies(
        df,
        "AQI",
        direction="high",
    )

    assert len(result) == 1
    assert result.iloc[0]["AQI"] == 500


def test_aqi_detection():
    df = pd.DataFrame({
        "AQI": [50, 52, 48, 51, 49, 500]
    })

    result = detect_aqi_anomalies(df)

    assert len(result) == 1


def test_weather_detection():
    df = pd.DataFrame({
        "temp_mean_C": [25, 26, 24, 25, 27, 80],
        "rainfall_mm": [1, 2, 0, 1, 3, 2],
        "humidity_mean_pct": [50, 52, 48, 51, 49, 50],
        "wind_max_kmh": [10, 12, 11, 9, 10, 11],
    })

    result = detect_weather_anomalies(df)

    assert not result.empty
    assert "anomaly_variable" in result.columns


def test_anomaly_summary():
    df = pd.DataFrame({
        "AQI": [50, 52, 48, 51, 49, 500],
        "temp_mean_C": [25, 26, 24, 25, 27, 80],
        "rainfall_mm": [1, 2, 0, 1, 3, 2],
        "humidity_mean_pct": [50, 52, 48, 51, 49, 50],
        "wind_max_kmh": [10, 12, 11, 9, 10, 11],
    })

    result = get_anomaly_summary(df)

    assert result["total_aqi_anomalies"] >= 1
    assert result["total_weather_anomalies"] >= 1
    assert result["total_anomalies"] >= 2


if __name__ == "__main__":
    test_iqr_detection()
    test_aqi_detection()
    test_weather_detection()
    test_anomaly_summary()

    print("All anomaly detection tests passed!")
