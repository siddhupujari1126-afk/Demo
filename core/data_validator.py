
import pandas as pd

REQUIRED_COLUMNS = [
    "date",
    "temp_max_C",
    "temp_min_C",
    "temp_mean_C",
    "rainfall_mm",
    "wind_max_kmh",
    "humidity_mean_pct",
    "sea_level_pressure_hPa",
    "cloud_cover_pct",
    "sunrise_IST",
    "sunset_IST",
    "day_length_hours",
    "AQI",
    "AQI_category",
    "AQI_main_pollutant",
    "AQI_stations",
    "weather_states",
    "AQI_states",
]


def validate_columns(df):
    """Check whether all required columns exist."""

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    return True


def validate_data(df):
    """Validate dataset quality and return a report."""

    validate_columns(df)

    dates = pd.to_datetime(df["date"], errors="coerce")
    valid_dates = dates.dropna().sort_values()

    missing_calendar_dates = 0

    if not valid_dates.empty:
        expected_days = (
            valid_dates.max() - valid_dates.min()
        ).days + 1

        missing_calendar_dates = (
            expected_days - valid_dates.nunique()
        )

    report = {
        "total_records": len(df),
        "total_columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "invalid_dates": int(dates.isna().sum()),
        "missing_calendar_dates": int(missing_calendar_dates),
        "negative_aqi": int(
            (pd.to_numeric(df["AQI"], errors="coerce") < 0).sum()
        ),
        "negative_rainfall": int(
            (pd.to_numeric(df["rainfall_mm"], errors="coerce") < 0).sum()
        ),
    }

    return report
