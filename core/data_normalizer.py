
import pandas as pd

NUMERIC_COLUMNS = [
    "temp_max_C",
    "temp_min_C",
    "temp_mean_C",
    "rainfall_mm",
    "wind_max_kmh",
    "humidity_mean_pct",
    "sea_level_pressure_hPa",
    "cloud_cover_pct",
    "day_length_hours",
    "AQI",
    "AQI_stations",
    "weather_states",
    "AQI_states",
]


def normalize_historical_data(df):
    df = df.copy()
    df.columns = df.columns.str.strip()

    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    for column in NUMERIC_COLUMNS:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    for column in ["AQI_category", "AQI_main_pollutant"]:
        if column in df.columns:
            df[column] = df[column].astype("string").str.strip()

    if "AQI_main_pollutant" in df.columns:
        df["AQI_main_pollutant"] = df["AQI_main_pollutant"].str.upper()

    if "date" in df.columns:
        df = df.dropna(subset=["date"])

    df = df.drop_duplicates()
    df = df.sort_values("date") if "date" in df.columns else df
    df = df.reset_index(drop=True)

    return df


def normalize_dataset(df):
    return normalize_historical_data(df)
