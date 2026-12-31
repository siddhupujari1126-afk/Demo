
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(
    page_title="India Environment Monitor",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 India Environment Monitoring Dashboard")

st.subheader("Weather and Air Pollution Management")

st.info("Welcome to the India Environment Monitoring System")

st.metric("Project Status", "Running")

st.write("Monitor India's environmental conditions using live API data.")

google_api_key = os.getenv("GOOGLE_API_KEY")

if google_api_key:
    st.success("Google API configuration detected.")
else:
    st.warning("Google API key not configured.")
