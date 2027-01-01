import pandas as pd
import streamlit as st

from analytics.environmental_insights import (
    generate_environmental_insights,
)

from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data
from analytics.seasonal_analysis import (
    get_seasonal_analysis,
    get_seasonal_pollutant_distribution,
    get_seasonal_aqi_category_distribution,
)

from visualization.climate_charts import (
    create_seasonal_aqi_chart,
    create_seasonal_temperature_chart,
    create_seasonal_rainfall_chart,
    create_seasonal_humidity_chart,
    create_seasonal_pollutant_chart,
)
from visualization.weather_charts import (
    create_temperature_trend,
    create_rainfall_trend,
    create_humidity_trend,
    create_weather_aqi_scatter,
    create_weather_correlation_heatmap,
)

from analytics.anomaly_detection import (
    detect_aqi_anomalies,
    detect_weather_anomalies,
    get_anomaly_summary,
)

from visualization.anomaly_charts import (
    create_aqi_anomaly_chart,
    create_weather_anomaly_chart,
    create_anomaly_distribution_chart,
)

st.title("Weather Analysis")
st.caption("Historical Weather Intelligence | AtmoSync")

# Load data
try:
    df, _ = get_historical_data()
    df = normalize_historical_data(df)
except Exception as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()

# Date filter
st.sidebar.header("Weather Filters")

min_date = df["date"].min().date()
max_date = df["date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    filtered_df = df[
        (df["date"].dt.date >= selected_dates[0]) &
        (df["date"].dt.date <= selected_dates[1])
    ]
else:
    filtered_df = df.copy()

if filtered_df.empty:
    st.warning("No weather records available for this date range.")
    st.stop()

# Weather metrics
st.subheader("Weather Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Temperature",
    f"{filtered_df['temp_mean_C'].mean():.1f} °C"
)

col2.metric(
    "Maximum Temperature",
    f"{filtered_df['temp_max_C'].max():.1f} °C"
)

col3.metric(
    "Average Humidity",
    f"{filtered_df['humidity_mean_pct'].mean():.1f}%"
)

col4.metric(
    "Total Rainfall",
    f"{filtered_df['rainfall_mm'].sum():.1f} mm"
)

st.divider()

# Temperature
st.subheader("Temperature Analysis")
st.plotly_chart(
    create_temperature_trend(filtered_df),
    use_container_width=True,
)

# Rainfall
st.subheader("Rainfall Analysis")
st.plotly_chart(
    create_rainfall_trend(filtered_df),
    use_container_width=True,
)

# Humidity
st.subheader("Humidity Analysis")
st.plotly_chart(
    create_humidity_trend(filtered_df),
    use_container_width=True,
)

st.divider()

# Weather and pollution relationship
st.subheader("Weather and Air Quality Relationship")

st.plotly_chart(
    create_weather_aqi_scatter(filtered_df),
    use_container_width=True,
)

st.subheader("Correlation Analysis")

st.plotly_chart(
    create_weather_correlation_heatmap(filtered_df),
    use_container_width=True,
)

st.info(
    "Note!! : This correlation heatmap shows the relationship between weather parameters and air quality index (AQI). "
)

# Dataset
with st.expander("View Weather Records"):
    st.dataframe(filtered_df, use_container_width=True)

st.caption("AtmoSync | Historical Weather Analysis")

# SEASONAL ENVIRONMENTAL ANALYSIS

st.divider()

st.header("Seasonal Environmental Intelligence")

st.caption(
    "Comparison of air quality and weather across "
    "Indian seasonal periods."
)

seasonal_df = get_seasonal_analysis(filtered_df)

seasonal_pollutants = get_seasonal_pollutant_distribution(
    filtered_df
)

seasonal_categories = get_seasonal_aqi_category_distribution(
    filtered_df
)

# Seasonal AQI
st.subheader("Seasonal AQI Comparison")

st.plotly_chart(
    create_seasonal_aqi_chart(seasonal_df),
    use_container_width=True,
)

# Temperature and rainfall
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        create_seasonal_temperature_chart(seasonal_df),
        use_container_width=True,
    )

with col2:
    st.plotly_chart(
        create_seasonal_rainfall_chart(seasonal_df),
        use_container_width=True,
    )

# Humidity
st.subheader("Seasonal Humidity")

st.plotly_chart(
    create_seasonal_humidity_chart(seasonal_df),
    use_container_width=True,
)

# Pollutants
st.subheader("Dominant Pollutants by Season")

st.plotly_chart(
    create_seasonal_pollutant_chart(seasonal_pollutants),
    use_container_width=True,
)

# Category distribution
st.subheader("AQI Category Distribution by Season")

import plotly.express as px

category_fig = px.bar(
    seasonal_categories,
    x="season",
    y="records",
    color="AQI_category",
    barmode="stack",
    title="Air Quality Categories Across Seasons",
    template="plotly_dark",
)

st.plotly_chart(
    category_fig,
    use_container_width=True,
)

# Detailed data
with st.expander("View Seasonal Analysis Tables"):
    st.write("Seasonal Summary")
    st.dataframe(seasonal_df, use_container_width=True)

    st.write("Seasonal Pollutant Distribution")
    st.dataframe(seasonal_pollutants, use_container_width=True)

    st.write("Seasonal AQI Categories")
    st.dataframe(seasonal_categories, use_container_width=True)


# ==========================================
# ENVIRONMENTAL ANOMALY DETECTION
# ==========================================

st.divider()

st.header("Environmental Anomaly Detection")

st.caption(
    "Identifying unusual air quality and weather patterns "
    "using statistical outlier detection."
)

# Detect anomalies
aqi_anomalies = detect_aqi_anomalies(filtered_df)

weather_anomalies = detect_weather_anomalies(filtered_df)

anomaly_summary = get_anomaly_summary(filtered_df)

# Metric cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "AQI Anomalies",
        anomaly_summary["total_aqi_anomalies"],
    )

with col2:
    st.metric(
        "Weather Anomalies",
        anomaly_summary["total_weather_anomalies"],
    )

with col3:
    st.metric(
        "Total Anomalies",
        anomaly_summary["total_anomalies"],
    )

# AQI anomaly visualization
st.subheader("Air Quality Anomalies")

aqi_chart_df = filtered_df.copy()

aqi_chart_df["anomaly"] = "Normal"

aqi_chart_df.loc[
    aqi_anomalies.index,
    "anomaly"
] = "Anomaly"

st.plotly_chart(
    create_aqi_anomaly_chart(aqi_chart_df),
    use_container_width=True,
)

# Weather anomaly visualization
st.subheader("Weather Anomalies")

if not weather_anomalies.empty:

    st.plotly_chart(
        create_weather_anomaly_chart(weather_anomalies),
        use_container_width=True,
    )

else:
    st.info("No weather anomalies detected in this date range.")

# Anomaly distribution
st.subheader("Anomaly Distribution")

distribution_data = [
    {
        "anomaly_variable": "AQI",
        "anomaly_count": len(aqi_anomalies),
    }
]

if not weather_anomalies.empty:
    weather_counts = (
        weather_anomalies["anomaly_variable"]
        .value_counts()
    )

    for variable, count in weather_counts.items():
        distribution_data.append({
            "anomaly_variable": variable,
            "anomaly_count": int(count),
        })

distribution_df = pd.DataFrame(distribution_data)

st.plotly_chart(
    create_anomaly_distribution_chart(distribution_df),
    use_container_width=True,
)

# Detailed anomaly records
with st.expander("View Detected Anomaly Records"):

    st.write("### AQI Anomalies")
    st.dataframe(
        aqi_anomalies,
        use_container_width=True,
    )

    st.write("### Weather Anomalies")
    st.dataframe(
        weather_anomalies,
        use_container_width=True,
    )

# ENVIRONMENTAL INSIGHTS ENGINE

st.divider()

st.header("AtmoSync Environmental Intelligence")

st.caption(
    "Automatically generated observations from historical "
    "air quality and weather data."
)

insights = generate_environmental_insights(filtered_df)

if insights:

    for index, insight in enumerate(insights, start=1):

        st.info(f"**Insight {index}**\n\n{insight}")

else:
    st.warning("No environmental insights available.")
