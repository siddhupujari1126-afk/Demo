
import streamlit as st

from config.constants import APP_NAME, APP_TAGLINE, APP_VERSION
from config.theme import configure_page
from config.settings import HISTORICAL_DATA_PATH, REFERENCE_DATA_PATH

configure_page()

# Main header
st.title("🌍 AtmoSync")

st.markdown(
    f"### {APP_TAGLINE}"
)

st.caption(f"Version {APP_VERSION}")

st.divider()

st.subheader("Air Pollution Index Dashboard")

st.write(
    """
    AtmoSync is an environmental monitoring and analytical
    platform designed to understand India's air pollution,
    weather patterns and environmental changes.

    Explore historical environmental trends and monitor
    current environmental conditions through separate
    analytical modules.
    """
)

# Dataset status
st.subheader("Data Source Status")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Historical Dataset")

    if HISTORICAL_DATA_PATH.exists():
        st.success("Historical dataset file found.")
    else:
        st.warning("Historical dataset not yet added.")

with col2:
    st.markdown("#### Air Pollution Reference")

    if REFERENCE_DATA_PATH.exists():
        st.success("India air pollution reference file found.")
    else:
        st.warning("Reference dataset not yet added.")

st.divider()

# Dashboard navigation overview
st.subheader("Explore AtmoSync")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 📊")
    st.markdown("**Historical Intelligence**")
    st.write(
        "Explore historical pollution, weather and "
        "environmental trends."
    )

with col2:
    st.markdown("### 🌤️")
    st.markdown("**Live Monitoring**")
    st.write(
        "Monitor current weather conditions and "
        "air quality using live data sources."
    )

with col3:
    st.markdown("### 🔍")
    st.markdown("**Environmental Insights**")
    st.write(
        "Identify anomalies, seasonal patterns and "
        "historical versus live differences."
    )

st.divider()

st.caption(
    "AtmoSync | India Environmental Intelligence & Monitoring System"
)
