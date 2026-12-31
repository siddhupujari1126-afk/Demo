
import pandas as pd


def get_aqi_statistics(df):
    """Calculate overall AQI statistics."""

    aqi = pd.to_numeric(df["AQI"], errors="coerce").dropna()

    if aqi.empty:
        return {}

    return {
        "average_aqi": round(aqi.mean(), 2),
        "median_aqi": round(aqi.median(), 2),
        "maximum_aqi": round(aqi.max(), 2),
        "minimum_aqi": round(aqi.min(), 2),
        "standard_deviation": round(aqi.std(), 2),
        "total_observations": len(aqi),
    }


def get_aqi_category_distribution(df):
    """Calculate the distribution of observed AQI categories."""

    categories = (
        df["AQI_category"]
        .fillna("Unknown")
        .value_counts()
        .reset_index()
    )

    categories.columns = ["category", "count"]

    total = categories["count"].sum()

    categories["percentage"] = (
        categories["count"] / total * 100
    ).round(2)

    return categories


def get_dominant_pollutants(df):
    """Identify the most frequently reported main pollutants."""

    pollutants = (
        df["AQI_main_pollutant"]
        .fillna("Unknown")
        .value_counts()
        .reset_index()
    )

    pollutants.columns = ["pollutant", "count"]

    total = pollutants["count"].sum()

    pollutants["percentage"] = (
        pollutants["count"] / total * 100
    ).round(2)

    return pollutants


def get_highest_pollution_days(df, limit=10):
    """Return the days with the highest recorded AQI."""

    result = df[["date", "AQI", "AQI_category", "AQI_main_pollutant"]].copy()

    result["AQI"] = pd.to_numeric(result["AQI"], errors="coerce")

    return (
        result.dropna(subset=["AQI"])
        .sort_values("AQI", ascending=False)
        .head(limit)
        .reset_index(drop=True)
    )


def get_lowest_pollution_days(df, limit=10):
    """Return the days with the lowest recorded AQI."""

    result = df[["date", "AQI", "AQI_category", "AQI_main_pollutant"]].copy()

    result["AQI"] = pd.to_numeric(result["AQI"], errors="coerce")

    return (
        result.dropna(subset=["AQI"])
        .sort_values("AQI", ascending=True)
        .head(limit)
        .reset_index(drop=True)
    )


def get_pollution_summary(df):
    """Generate a consolidated pollution analysis."""

    return {
        "statistics": get_aqi_statistics(df),
        "category_distribution": get_aqi_category_distribution(df),
        "dominant_pollutants": get_dominant_pollutants(df),
        "highest_pollution_days": get_highest_pollution_days(df),
        "lowest_pollution_days": get_lowest_pollution_days(df),
    }
