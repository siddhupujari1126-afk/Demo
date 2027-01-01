
import plotly.express as px


def create_temperature_trend(df):
    fig = px.line(
        df,
        x="date",
        y=["temp_max_C", "temp_min_C", "temp_mean_C"],
        title="Historical Temperature Trends",
        labels={
            "value": "Temperature (°C)",
            "date": "Date",
            "variable": "Temperature Type",
        },
        template="plotly_dark",
    )

    return fig


def create_rainfall_trend(df):
    data = df.copy()
    data["year_month"] = (
        data["date"].dt.to_period("M").astype(str)
    )

    monthly = (
        data.groupby("year_month", as_index=False)
        ["rainfall_mm"].sum()
    )

    fig = px.bar(
        monthly,
        x="year_month",
        y="rainfall_mm",
        title="Monthly Rainfall Trend",
        labels={
            "year_month": "Month",
            "rainfall_mm": "Rainfall (mm)",
        },
        template="plotly_dark",
    )

    return fig


def create_humidity_trend(df):
    fig = px.line(
        df,
        x="date",
        y="humidity_mean_pct",
        title="Historical Humidity Trend",
        labels={
            "date": "Date",
            "humidity_mean_pct": "Humidity (%)",
        },
        template="plotly_dark",
    )

    return fig


def create_weather_aqi_scatter(df):
    fig = px.scatter(
        df,
        x="temp_mean_C",
        y="AQI",
        color="AQI_category",
        hover_data=["date", "rainfall_mm", "humidity_mean_pct"],
        title="Temperature vs AQI",
        labels={
            "temp_mean_C": "Mean Temperature (°C)",
            "AQI": "Air Quality Index",
        },
        template="plotly_dark",
    )

    return fig


def create_weather_correlation_heatmap(df):
    columns = [
        "temp_mean_C",
        "rainfall_mm",
        "wind_max_kmh",
        "humidity_mean_pct",
        "cloud_cover_pct",
        "AQI",
    ]

    correlation = df[columns].corr()

    fig = px.imshow(
        correlation,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="Weather and AQI Correlation Heatmap",
        template="plotly_dark",
    )

    return fig
