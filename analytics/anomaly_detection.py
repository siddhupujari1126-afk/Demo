
import pandas as pd


WEATHER_COLUMNS = [
    "temp_mean_C",
    "rainfall_mm",
    "humidity_mean_pct",
    "wind_max_kmh",
]


def detect_iqr_anomalies(df, column, direction="both"):
    """
    Detect statistical outliers using the IQR method.
    """
    if column not in df.columns:
        raise ValueError(f"Column not found: {column}")

    values = pd.to_numeric(df[column], errors="coerce")
    valid = values.dropna()

    if valid.empty:
        return pd.DataFrame()

    q1 = valid.quantile(0.25)
    q3 = valid.quantile(0.75)
    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    if direction == "high":
        mask = values > upper_bound
    elif direction == "low":
        mask = values < lower_bound
    else:
        mask = (values < lower_bound) | (values > upper_bound)

    anomalies = df.loc[mask].copy()

    if anomalies.empty:
        return pd.DataFrame()

    anomalies["anomaly_variable"] = column
    anomalies["anomaly_value"] = values.loc[mask]
    anomalies["lower_bound"] = lower_bound
    anomalies["upper_bound"] = upper_bound

    return anomalies


def detect_aqi_anomalies(df):
    """
    Detect unusually high AQI readings.
    """
    return detect_iqr_anomalies(
        df,
        column="AQI",
        direction="high",
    )


def detect_weather_anomalies(df):
    """
    Detect unusual weather measurements.
    """
    results = []

    for column in WEATHER_COLUMNS:
        anomalies = detect_iqr_anomalies(
            df,
            column=column,
            direction="both",
        )

        if not anomalies.empty:
            results.append(anomalies)

    if not results:
        return pd.DataFrame()

    return pd.concat(results, ignore_index=True)


def get_anomaly_summary(df):
    """
    Generate a summary of detected anomalies.
    """
    aqi_anomalies = detect_aqi_anomalies(df)
    weather_anomalies = detect_weather_anomalies(df)

    return {
        "total_aqi_anomalies": len(aqi_anomalies),
        "total_weather_anomalies": len(weather_anomalies),
        "total_anomalies": (
            len(aqi_anomalies) + len(weather_anomalies)
        ),
    }
