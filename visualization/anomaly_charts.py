
import plotly.express as px


def create_aqi_anomaly_chart(df):
    fig = px.scatter(
        df,
        x="date",
        y="AQI",
        color="anomaly",
        hover_data=["AQI_category", "AQI_main_pollutant"],
        title="AQI Anomaly Detection",
        color_discrete_map={
            "Normal": "#00B8D9",
            "Anomaly": "#FF4B4B",
        },
        template="plotly_dark",
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Air Quality Index",
    )

    return fig


def create_weather_anomaly_chart(df):
    fig = px.scatter(
        df,
        x="date",
        y="anomaly_value",
        color="anomaly_variable",
        hover_data=["lower_bound", "upper_bound"],
        title="Weather Anomaly Detection",
        template="plotly_dark",
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Measured Value",
    )

    return fig


def create_anomaly_distribution_chart(df):
    fig = px.bar(
        df,
        x="anomaly_variable",
        y="anomaly_count",
        color="anomaly_variable",
        title="Anomaly Distribution by Variable",
        template="plotly_dark",
    )

    fig.update_layout(
        xaxis_title="Environmental Variable",
        yaxis_title="Number of Anomalies",
        showlegend=False,
    )

    return fig
