
import pandas as pd


def normalize_column_names(df):
    """Standardize column names."""
    df = df.copy()
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_")
    )
    return df


def normalize_dates(df):
    """Convert dates into pandas datetime format."""
    df = df.copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df


def normalize_numeric_columns(df):
    """Convert measurable fields into numeric types."""

    numeric_columns = [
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

    df = df.copy()

    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

    return df


def normalize_text_columns(df):
    """Remove unnecessary whitespace from text fields."""

    text_columns = [
        "AQI_category",
        "AQI_main_pollutant",
        "sunrise_IST",
        "sunset_IST",
    ]

    df = df.copy()

    for column in text_columns:
        if column in df.columns:
            df[column] = (
                df[column]
                .astype("string")
                .str.strip()
            )

    return df


def normalize_dataset(df):
    """Run all normalization operations."""

    df = normalize_column_names(df)
    df = normalize_dates(df)
    df = normalize_numeric_columns(df)
    df = normalize_text_columns(df)

    return df
