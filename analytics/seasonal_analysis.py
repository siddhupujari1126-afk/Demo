
import pandas as pd


SEASON_ORDER = [
    "Winter",
    "Summer",
    "Monsoon",
    "Post-Monsoon",
]


def prepare_seasonal_data(df):
    """Prepare dataset and assign Indian meteorological seasons."""

    data = df.copy()

    data["date"] = pd.to_datetime(
        data["date"], errors="coerce"
    )

    data["AQI"] = pd.to_numeric(
        data["AQI"], errors="coerce"
    )

    data = data.dropna(subset=["date", "AQI"])

    month = data["date"].dt.month

    conditions = [
        month.isin([12, 1, 2]),
        month.isin([3, 4, 5]),
        month.isin([6, 7, 8, 9]),
        month.isin([10, 11]),
    ]

    choices = SEASON_ORDER

    data["season"] = pd.Series(
        pd.NA, index=data.index, dtype="string"
    )

    for condition, season in zip(conditions, choices):
        data.loc[condition, "season"] = season

    # December belongs to the winter beginning in the next year.
    data["season_year"] = data["date"].dt.year

    data.loc[
        data["date"].dt.month == 12,
        "season_year"
    ] += 1

    return data


def get_seasonal_aqi_summary(df):
    """Calculate AQI statistics for each season."""

    data = prepare_seasonal_data(df)

    summary = (
        data.groupby("season", observed=True)["AQI"]
        .agg(["mean", "median", "min", "max", "std", "count"])
        .reindex(SEASON_ORDER)
        .reset_index()
    )

    summary.columns = [
        "season",
        "average_aqi",
        "median_aqi",
        "minimum_aqi",
        "maximum_aqi",
        "aqi_std",
        "observations",
    ]

    return summary.round(2)


def get_yearly_seasonal_trends(df):
    """Compare seasonal AQI across different season-years."""

    data = prepare_seasonal_data(df)

    summary = (
        data.groupby(
            ["season_year", "season"],
            observed=True
        )["AQI"]
        .agg(["mean", "count"])
        .reset_index()
    )

    summary.columns = [
        "year",
        "season",
        "average_aqi",
        "observations",
    ]

    return summary.round(2)


def get_seasonal_category_distribution(df):
    """Calculate AQI category distribution within each season."""

    data = prepare_seasonal_data(df)

    if "AQI_category" not in data.columns:
        raise ValueError("AQI_category column is missing.")

    result = (
        data.groupby(
            ["season", "AQI_category"],
            observed=True
        )
        .size()
        .reset_index(name="count")
    )

    result["percentage"] = (
        result["count"]
        / result.groupby("season")["count"].transform("sum")
        * 100
    ).round(2)

    return result


def get_seasonal_weather_summary(df):
    """Compare weather conditions across seasons."""

    data = prepare_seasonal_data(df)

    weather_columns = [
        "temp_mean_C",
        "rainfall_mm",
        "humidity_mean_pct",
        "wind_max_kmh",
        "cloud_cover_pct",
    ]

    available_columns = [
        column for column in weather_columns
        if column in data.columns
    ]

    summary = (
        data.groupby("season", observed=True)[available_columns]
        .mean()
        .reindex(SEASON_ORDER)
        .reset_index()
    )

    return summary.round(2)


def get_seasonal_pollutant_distribution(df):
    """Identify reported main pollutants in each season."""

    data = prepare_seasonal_data(df)

    if "AQI_main_pollutant" not in data.columns:
        raise ValueError("AQI_main_pollutant column is missing.")

    result = (
        data.groupby(
            ["season", "AQI_main_pollutant"],
            observed=True
        )
        .size()
        .reset_index(name="count")
    )

    result["percentage"] = (
        result["count"]
        / result.groupby("season")["count"].transform("sum")
        * 100
    ).round(2)

    return result


def get_best_and_worst_seasons(df):
    """Identify the cleanest and most polluted seasons."""

    summary = get_seasonal_aqi_summary(df).dropna(
        subset=["average_aqi"]
    )

    if summary.empty:
        return {
            "cleanest_season": None,
            "most_polluted_season": None,
        }

    cleanest = summary.loc[
        summary["average_aqi"].idxmin()
    ]

    most_polluted = summary.loc[
        summary["average_aqi"].idxmax()
    ]

    return {
        "cleanest_season": cleanest.to_dict(),
        "most_polluted_season": most_polluted.to_dict(),
    }


def get_seasonal_summary(df):
    """Generate complete seasonal analysis."""

    return {
        "seasonal_aqi": get_seasonal_aqi_summary(df),
        "yearly_seasonal_trends": get_yearly_seasonal_trends(df),
        "category_distribution": get_seasonal_category_distribution(df),
        "weather_summary": get_seasonal_weather_summary(df),
        "pollutant_distribution": get_seasonal_pollutant_distribution(df),
        "best_and_worst_seasons": get_best_and_worst_seasons(df),
    }
