
import pandas as pd

from core.data_normalizer import normalize_dataset


def remove_duplicates(df):
    """Remove duplicate records."""
    return df.drop_duplicates().reset_index(drop=True)


def handle_missing_values(df):
    """Handle missing values without inventing AQI observations."""

    df = df.copy()

    df = df.dropna(subset=["date"])

    df = df.dropna(subset=["AQI"])

    weather_columns = [
        "temp_max_C",
        "temp_min_C",
        "temp_mean_C",
        "rainfall_mm",
        "wind_max_kmh",
        "humidity_mean_pct",
        "sea_level_pressure_hPa",
        "cloud_cover_pct",
        "day_length_hours",
    ]

    for column in weather_columns:
        if column in df.columns:
            median_value = df[column].median()

            if pd.notna(median_value):
                df[column] = df[column].fillna(median_value)

    # Keep missing categorical values explicitly labelled.
    categorical_columns = [
        "AQI_category",
        "AQI_main_pollutant",
    ]

    for column in categorical_columns:
        if column in df.columns:
            df[column] = df[column].fillna("Unknown")

    return df


def validate_ranges(df):
    """Remove records containing physically invalid values."""

    df = df.copy()

    range_rules = {
        "AQI": (0, 500),
        "rainfall_mm": (0, None),
        "humidity_mean_pct": (0, 100),
        "cloud_cover_pct": (0, 100),
        "wind_max_kmh": (0, None),
        "AQI_stations": (0, None),
        "temp_max_C": (None, None),
        "temp_min_C": (None, None),
        "temp_mean_C": (None, None),
        "sea_level_pressure_hPa": (None, None),
        "day_length_hours": (0, 24),
    }

    for column, (minimum, maximum) in range_rules.items():
        if column not in df.columns:
            continue

        if minimum is not None:
            df = df[df[column] >= minimum]

        if maximum is not None:
            df = df[df[column] <= maximum]

    # Minimum temperature should not exceed maximum temperature.
    if {"temp_min_C", "temp_max_C"}.issubset(df.columns):
        df = df[
            df["temp_min_C"] <= df["temp_max_C"]
        ]

    return df.reset_index(drop=True)


def process_historical_data(df):
    """Complete historical data cleaning pipeline."""

    original_records = len(df)

    df = normalize_dataset(df)

    df = remove_duplicates(df)

    df = handle_missing_values(df)

    df = validate_ranges(df)

    df = df.sort_values("date").reset_index(drop=True)

    processing_report = {
        "original_records": original_records,
        "processed_records": len(df),
        "removed_records": original_records - len(df),
        "remaining_missing_values": int(
            df.isnull().sum().sum()
        ),
        "duplicate_records": int(df.duplicated().sum()),
    }

    return df, processing_report
