
import pandas as pd


def assign_season(month):
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Summer"
    elif month in [6, 7, 8, 9]:
        return "Monsoon"
    else:
        return "Post-Monsoon"


def get_seasonal_analysis(df):
    data = df.copy()

    data["season"] = data["date"].dt.month.apply(
        assign_season
    )

    seasonal = (
        data.groupby("season")
        .agg(
            average_aqi=("AQI", "mean"),
            maximum_aqi=("AQI", "max"),
            average_temperature=("temp_mean_C", "mean"),
            average_humidity=("humidity_mean_pct", "mean"),
            total_rainfall=("rainfall_mm", "sum"),
            record_count=("AQI", "count"),
        )
        .round(2)
        .reset_index()
    )

    return seasonal


def get_seasonal_pollutant_distribution(df):
    data = df.copy()

    data["season"] = data["date"].dt.month.apply(
        assign_season
    )

    return (
        data.groupby(["season", "AQI_main_pollutant"])
        .size()
        .reset_index(name="records")
    )


def get_seasonal_aqi_category_distribution(df):
    data = df.copy()

    data["season"] = data["date"].dt.month.apply(
        assign_season
    )

    return (
        data.groupby(["season", "AQI_category"])
        .size()
        .reset_index(name="records")
    )
