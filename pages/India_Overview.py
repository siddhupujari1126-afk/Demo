
import streamlit as st
import pandas as pd

from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data

from visualization.pollution_charts import (
    create_daily_aqi_chart,
    create_yearly_aqi_chart,
    create_monthly_aqi_chart,
    create_pollutant_distribution_chart,
    create_aqi_category_chart,
)

st.set_page_config(
    page_title="AtmoSync | India Overview",
    page_icon="🌍",
    layout="wide",
)

st.title("🌍 AtmoSync")
st.subheader("India Environmental Intelligence Dashboard")

# Load dataset
try:
    df, validation_report = get_historical_data()
    df = normalize_historical_data(df)
except Exception as error:
    st.error(f"Unable to load historical data: {error}")
    st.stop()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

start_date = df["date"].min().date()
end_date = df["date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(start_date, end_date),
    min_value=start_date,
    max_value=end_date,
)

if isinstance(selected_dates, tuple) and len(selected_dates) == 2:
    filtered_df = df[
        (df["date"].dt.date >= selected_dates[0]) &
        (df["date"].dt.date <= selected_dates[1])
    ]
else:
    filtered_df = df.copy()

if filtered_df.empty:
    st.warning("No records found for the selected date range.")
    st.stop()

# Summary metrics
st.markdown("## Air Quality Overview")

avg_aqi = filtered_df["AQI"].mean()
max_aqi = filtered_df["AQI"].max()
min_aqi = filtered_df["AQI"].min()
total_records = len(filtered_df)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Average AQI", f"{avg_aqi:.1f}")
col2.metric("Maximum AQI", f"{max_aqi:.0f}")
col3.metric("Minimum AQI", f"{min_aqi:.0f}")
col4.metric("Total Records", f"{total_records:,}")

st.divider()

# AQI trend
st.markdown("## Historical AQI Trends")
st.plotly_chart(
    create_daily_aqi_chart(filtered_df),
    use_container_width=True,
)

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        create_yearly_aqi_chart(filtered_df),
        use_container_width=True,
    )

with col2:
    st.plotly_chart(
        create_monthly_aqi_chart(filtered_df),
        use_container_width=True,
    )

st.divider()

# Distribution charts
st.markdown("## Pollution Distribution")

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        create_pollutant_distribution_chart(filtered_df),
        use_container_width=True,
    )

with col2:
    st.plotly_chart(
        create_aqi_category_chart(filtered_df),
        use_container_width=True,
    )

# Raw data
with st.expander("View Historical Dataset"):
    st.dataframe(filtered_df, use_container_width=True)

# Validation information
from core.data_quality import check_data_quality

with st.expander("Dataset Information"):
    quality_report = check_data_quality(df)

    st.write("### Dataset Quality Report")

    for key, value in quality_report.items():
        st.write(f"**{key.replace('_', ' ').title()}:** {value}")

    st.write("### Dataset Date Range")
    st.write(f"{start_date} to {end_date}")

    st.write("### Missing Dates")
    st.write(quality_report["missing_date_list"])

st.caption(
    "AtmoSync | Historical Environmental Intelligence | India"
)
