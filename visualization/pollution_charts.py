
import plotly.express as px


def create_daily_aqi_chart(df):
    fig = px.line(
        df,
        x="date",
        y="AQI",
        color="AQI_category",
        title="Daily Air Quality Index Trend",
        hover_data=["AQI_main_pollutant"],
        template="plotly_dark",
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="AQI",
        legend_title="AQI Category",
        hovermode="x unified",
    )

    return fig


def create_yearly_aqi_chart(df):
    yearly = (
        df.assign(year=df["date"].dt.year)
        .groupby("year", as_index=False)["AQI"]
        .mean()
    )

    fig = px.bar(
        yearly,
        x="year",
        y="AQI",
        title="Average AQI by Year",
        template="plotly_dark",
        text_auto=".1f",
    )

    fig.update_layout(
        xaxis_title="Year",
        yaxis_title="Average AQI",
    )

    return fig


def create_monthly_aqi_chart(df):
    monthly = (
        df.assign(month=df["date"].dt.month)
        .groupby("month", as_index=False)["AQI"]
        .mean()
    )

    fig = px.bar(
        monthly,
        x="month",
        y="AQI",
        title="Average AQI by Month",
        template="plotly_dark",
        text_auto=".1f",
    )

    fig.update_layout(
        xaxis_title="Month (1–12)",
        yaxis_title="Average AQI",
    )

    return fig


def create_pollutant_distribution_chart(df):
    pollutant_data = (
        df["AQI_main_pollutant"]
        .value_counts()
        .reset_index()
    )

    pollutant_data.columns = ["Pollutant", "Records"]

    fig = px.pie(
        pollutant_data,
        names="Pollutant",
        values="Records",
        title="Dominant Pollutant Distribution",
        template="plotly_dark",
        hole=0.45,
    )

    return fig


def create_aqi_category_chart(df):
    category_data = (
        df["AQI_category"]
        .value_counts()
        .reset_index()
    )

    category_data.columns = ["Category", "Records"]

    fig = px.bar(
        category_data,
        x="Category",
        y="Records",
        title="AQI Category Distribution",
        template="plotly_dark",
        text_auto=True,
    )

    return fig
