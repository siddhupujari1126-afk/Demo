
import pandas as pd


def get_aqi_summary(df):
    return {
        "average_aqi": round(df["AQI"].mean(), 2),
        "maximum_aqi": int(df["AQI"].max()),
        "minimum_aqi": int(df["AQI"].min()),
        "median_aqi": round(df["AQI"].median(), 2),
        "total_records": len(df),
    }


def get_aqi_category_distribution(df):
    return (
        df["AQI_category"]
        .value_counts()
        .reset_index()
        .rename(columns={
            "index": "AQI_category",
            "count": "records"
        })
    )


def get_yearly_aqi_trend(df):
    data = df.copy()
    data["year"] = data["date"].dt.year

    return (
        data.groupby("year")["AQI"]
        .agg(["mean", "min", "max"])
        .round(2)
        .reset_index()
    )


def get_monthly_aqi_trend(df):
    data = df.copy()
    data["month"] = data["date"].dt.month

    return (
        data.groupby("month")["AQI"]
        .mean()
        .round(2)
        .reset_index(name="average_aqi")
    )


def get_daily_aqi_trend(df):
    return df[["date", "AQI", "AQI_category"]].copy()


def get_main_pollutant_distribution(df):
    return (
        df["AQI_main_pollutant"]
        .value_counts()
        .reset_index()
        .rename(columns={
            "index": "main_pollutant",
            "count": "records"
        })
    )
