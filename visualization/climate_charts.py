
import plotly.express as px


def create_seasonal_aqi_chart(df):
    fig = px.bar(
        df,
        x="season",
        y="average_aqi",
        color="season",
        text_auto=".1f",
        title="Average AQI Across Indian Seasons",
        template="plotly_dark",
    )

    fig.update_layout(
        xaxis_title="Season",
        yaxis_title="Average AQI",
        showlegend=False,
    )

    return fig


def create_seasonal_temperature_chart(df):
    fig = px.bar(
        df,
        x="season",
        y="average_temperature",
        color="season",
        text_auto=".1f",
        title="Average Temperature by Season",
        template="plotly_dark",
    )

    fig.update_layout(
        xaxis_title="Season",
        yaxis_title="Temperature (°C)",
        showlegend=False,
    )

    return fig


def create_seasonal_rainfall_chart(df):
    fig = px.bar(
        df,
        x="season",
        y="total_rainfall",
        color="season",
        text_auto=".1f",
        title="Total Rainfall by Season",
        template="plotly_dark",
    )

    fig.update_layout(
        xaxis_title="Season",
        yaxis_title="Rainfall (mm)",
        showlegend=False,
    )

    return fig


def create_seasonal_humidity_chart(df):
    fig = px.bar(
        df,
        x="season",
        y="average_humidity",
        color="season",
        text_auto=".1f",
        title="Average Humidity by Season",
        template="plotly_dark",
    )

    fig.update_layout(
        xaxis_title="Season",
        yaxis_title="Humidity (%)",
        showlegend=False,
    )

    return fig


def create_seasonal_pollutant_chart(df):
    fig = px.bar(
        df,
        x="season",
        y="records",
        color="AQI_main_pollutant",
        barmode="group",
        title="Dominant Pollutants Across Seasons",
        template="plotly_dark",
    )

    return fig
