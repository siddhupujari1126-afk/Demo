
import pandas as pd


def prepare_trend_data(df):
    """Prepare chronological AQI data for trend analysis."""

    data = df[["date", "AQI"]].copy()

    data["date"] = pd.to_datetime(
        data["date"], errors="coerce"
    )

    data["AQI"] = pd.to_numeric(
        data["AQI"], errors="coerce"
    )

    data = data.dropna(subset=["date", "AQI"])

    return (
        data.sort_values("date")
        .drop_duplicates(subset=["date"], keep="last")
        .reset_index(drop=True)
    )


def get_daily_aqi_trend(df):
    """Return daily AQI observations."""

    return prepare_trend_data(df)


def get_monthly_aqi_trend(df):
    """Calculate monthly average, minimum and maximum AQI."""

    data = prepare_trend_data(df)

    data["year_month"] = data["date"].dt.to_period("M")

    monthly = (
        data.groupby("year_month")["AQI"]
        .agg(["mean", "min", "max", "count"])
        .reset_index()
    )

    monthly["year_month"] = monthly["year_month"].astype(str)

    monthly.columns = [
        "month",
        "average_aqi",
        "minimum_aqi",
        "maximum_aqi",
        "observations",
    ]

    return monthly.round({
        "average_aqi": 2,
        "minimum_aqi": 2,
        "maximum_aqi": 2,
    })


def get_yearly_aqi_trend(df):
    """Calculate yearly AQI statistics."""

    data = prepare_trend_data(df)

    data["year"] = data["date"].dt.year

    yearly = (
        data.groupby("year")["AQI"]
        .agg(["mean", "min", "max", "count"])
        .reset_index()
    )

    yearly.columns = [
        "year",
        "average_aqi",
        "minimum_aqi",
        "maximum_aqi",
        "observations",
    ]

    return yearly.round({
        "average_aqi": 2,
        "minimum_aqi": 2,
        "maximum_aqi": 2,
    })


def get_month_over_month_change(df):
    """Calculate percentage change in monthly average AQI."""

    monthly = get_monthly_aqi_trend(df).copy()

    monthly["previous_month_aqi"] = (
        monthly["average_aqi"].shift(1)
    )

    monthly["change"] = (
        monthly["average_aqi"]
        - monthly["previous_month_aqi"]
    ).round(2)

    monthly["change_percentage"] = (
        monthly["average_aqi"]
        .pct_change(fill_method=None)
        .mul(100)
        .round(2)
    )

    return monthly


def get_year_over_year_change(df):
    """Calculate percentage change in yearly average AQI."""

    yearly = get_yearly_aqi_trend(df).copy()

    yearly["previous_year_aqi"] = (
        yearly["average_aqi"].shift(1)
    )

    yearly["change"] = (
        yearly["average_aqi"]
        - yearly["previous_year_aqi"]
    ).round(2)

    yearly["change_percentage"] = (
        yearly["average_aqi"]
        .pct_change(fill_method=None)
        .mul(100)
        .round(2)
    )

    return yearly


def get_rolling_aqi_average(df, window=7):
    """
    Calculate time-based rolling AQI averages.

    Uses calendar-day windows, so missing dates are not
    silently treated as consecutive observations.
    """

    if window <= 0:
        raise ValueError("Window must be greater than zero.")

    data = prepare_trend_data(df)

    if data.empty:
        data[f"{window}_day_average"] = pd.Series(dtype=float)
        return data

    result = data.set_index("date").copy()

    result[f"{window}_day_average"] = (
        result["AQI"]
        .rolling(f"{window}D", min_periods=1)
        .mean()
        .round(2)
    )

    return result.reset_index()


def get_7_day_rolling_average(df):
    """Calculate 7-calendar-day rolling AQI average."""

    return get_rolling_aqi_average(df, window=7)


def get_30_day_rolling_average(df):
    """Calculate 30-calendar-day rolling AQI average."""

    return get_rolling_aqi_average(df, window=30)


def get_best_and_worst_months(df):
    """Identify months with the lowest and highest average AQI."""

    monthly = get_monthly_aqi_trend(df)

    if monthly.empty:
        return {
            "best_month": None,
            "worst_month": None,
        }

    best = monthly.loc[monthly["average_aqi"].idxmin()]
    worst = monthly.loc[monthly["average_aqi"].idxmax()]

    return {
        "best_month": best.to_dict(),
        "worst_month": worst.to_dict(),
    }


def get_trend_summary(df):
    """Generate a consolidated trend analysis."""

    return {
        "daily_trend": get_daily_aqi_trend(df),
        "monthly_trend": get_monthly_aqi_trend(df),
        "yearly_trend": get_yearly_aqi_trend(df),
        "monthly_change": get_month_over_month_change(df),
        "yearly_change": get_year_over_year_change(df),
        "rolling_7_day": get_7_day_rolling_average(df),
        "rolling_30_day": get_30_day_rolling_average(df),
        "best_worst_months": get_best_and_worst_months(df),
    }
