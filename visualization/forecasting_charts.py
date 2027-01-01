
import plotly.express as px
import plotly.graph_objects as go


def create_actual_vs_predicted_chart(df):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["date"],
            y=df["actual_aqi"],
            mode="lines",
            name="Actual AQI",
            line=dict(width=2),
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["date"],
            y=df["predicted_aqi"],
            mode="lines",
            name="Predicted AQI",
            line=dict(width=2, dash="dash"),
        )
    )

    fig.update_layout(
        title="Actual vs Predicted AQI",
        xaxis_title="Date",
        yaxis_title="AQI",
        template="plotly_dark",
        hovermode="x unified",
        legend_title="AQI Data",
    )

    return fig


def create_future_forecast_chart(historical_df, forecast_df):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=historical_df["date"],
            y=historical_df["AQI"],
            mode="lines",
            name="Historical AQI",
            line=dict(width=2),
        )
    )

    fig.add_trace(
        go.Scatter(
            x=forecast_df["date"],
            y=forecast_df["predicted_aqi"],
            mode="lines+markers",
            name="Forecasted AQI",
            line=dict(width=2, dash="dash"),
            marker=dict(size=7),
        )
    )

    fig.update_layout(
        title="Future AQI Forecast",
        xaxis_title="Date",
        yaxis_title="AQI",
        template="plotly_dark",
        hovermode="x unified",
    )

    return fig


def create_forecast_error_chart(df):

    error_df = df.copy()

    error_df["absolute_error"] = (
        error_df["actual_aqi"] - error_df["predicted_aqi"]
    ).abs()

    fig = px.bar(
        error_df,
        x="date",
        y="absolute_error",
        title="AQI Forecast Absolute Error",
        template="plotly_dark",
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Absolute Error (AQI Points)",
        hovermode="x unified",
    )

    return fig
