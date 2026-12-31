
from core.data_loader import load_historical_data
from core.data_validator import validate_data


def get_historical_data():
    """Load historical data and return it with validation results."""
    df = load_historical_data()
    report = validate_data(df)

    return df, report


def get_dataset_summary(df):
    """Generate a summary of the historical dataset."""
    return {
        "records": len(df),
        "columns": len(df.columns),
        "start_date": df["date"].min(),
        "end_date": df["date"].max(),
        "average_aqi": round(df["AQI"].mean(), 2),
        "maximum_aqi": df["AQI"].max(),
        "minimum_aqi": df["AQI"].min(),
        "average_temperature": round(df["temp_mean_C"].mean(), 2),
        "average_humidity": round(df["humidity_mean_pct"].mean(), 2),
        "total_rainfall": round(df["rainfall_mm"].sum(), 2),
    }
