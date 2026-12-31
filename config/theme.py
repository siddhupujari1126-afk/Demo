
import streamlit as st
from config.settings import CSS_PATH


def load_custom_css():
    """Load the application's custom CSS."""

    if CSS_PATH.exists():
        with open(CSS_PATH, "r", encoding="utf-8") as file:
            css = file.read()

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )


def configure_page():
    """Configure common Streamlit page settings."""

    st.set_page_config(
        page_title="AtmoSync | Environmental Intelligence",
        page_icon="🌍",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    load_custom_css()
