
import pandas as pd


def check_data_quality(df):
    df = df.copy()
    report = {}

    report["total_records"] = len(df)
    report["total_columns"] = len(df.columns)

    # Missing values
    report["missing_values"] = int(df.isnull().sum().sum())

    # Duplicate records
    report["duplicate_records"] = int(df.duplicated().sum())

    # Invalid dates
    dates = pd.to_datetime(df["date"], errors="coerce")
    report["invalid_dates"] = int(dates.isna().sum())

    # Missing calendar dates
    valid_dates = dates.dropna().dt.normalize().drop_duplicates()

    if not valid_dates.empty:
        full_calendar = pd.date_range(
            start=valid_dates.min(),
            end=valid_dates.max(),
            freq="D"
        )

        missing_dates = full_calendar.difference(valid_dates)

        report["missing_calendar_dates"] = len(missing_dates)

        report["missing_date_list"] = [
            date.strftime("%Y-%m-%d")
            for date in missing_dates
        ]
    else:
        report["missing_calendar_dates"] = 0
        report["missing_date_list"] = []

    # AQI validation
    aqi = pd.to_numeric(df["AQI"], errors="coerce")
    report["invalid_aqi"] = int(
        ((aqi < 0) | (aqi > 500)).sum()
    )

    # Temperature validation
    min_temp = pd.to_numeric(df["temp_min_C"], errors="coerce")
    max_temp = pd.to_numeric(df["temp_max_C"], errors="coerce")

    report["invalid_temperature"] = int(
        (min_temp > max_temp).sum()
    )

    # Humidity validation
    humidity = pd.to_numeric(
        df["humidity_mean_pct"], errors="coerce"
    )

    report["invalid_humidity"] = int(
        ((humidity < 0) | (humidity > 100)).sum()
    )

    # Rainfall validation
    rainfall = pd.to_numeric(
        df["rainfall_mm"], errors="coerce"
    )

    report["negative_rainfall"] = int(
        (rainfall < 0).sum()
    )

    # Cloud cover validation
    cloud = pd.to_numeric(
        df["cloud_cover_pct"], errors="coerce"
    )

    report["invalid_cloud_cover"] = int(
        ((cloud < 0) | (cloud > 100)).sum()
    )

    return report
