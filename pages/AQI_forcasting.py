
import streamlit as st
import pandas as pd
import plotly.express as px

from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data

from analytics.forecasting import (
    train_aqi_forecasting_model,
    forecast_future_aqi,
)

from analytics.forecast_risks import analyze_forecast_risk

from visualization.forecasting_charts import (
    create_actual_vs_predicted_chart,
    create_future_forecast_chart,
    create_forecast_error_chart,
)


st.set_page_config(
    page_title="AQI Forecasting | AtmoSync",
    page_icon="🌤️",
    layout="wide",
)

st.title("AQI Forecasting")
st.caption("Machine Learning Powered Air Quality Prediction System")

st.markdown("---")


try:
    df, report = get_historical_data()
    df = normalize_historical_data(df)

    if df.empty:
        st.error("No historical AQI data available.")
        st.stop()

except Exception as e:
    st.error(f"Unable to load historical data: {e}")
    st.stop()


st.subheader("Forecast Configuration")

col1, col2 = st.columns(2)

with col1:
    forecast_days = st.selectbox(
        "Select Forecast Horizon",
        [7, 14, 30],
        format_func=lambda x: f"{x} Days",
    )

with col2:
    st.metric("Historical Records", len(df))


st.markdown("---")


with st.spinner("Training and validating forecasting models..."):
    try:
        model, metrics, comparison = train_aqi_forecasting_model(df)

        forecast = forecast_future_aqi(
            df,
            model,
            days=forecast_days,
            interval_radius=metrics["interval_radius"],
        )

        risk_forecast, risk_summary = analyze_forecast_risk(forecast)

    except Exception as e:
        st.error(f"Unable to generate AQI forecast: {e}")
        st.stop()


required_metrics = {
    "mae",
    "rmse",
    "r2",
    "bias",
    "performance",
    "interval_radius",
    "interval_level",
    "selected_model",
    "model_comparison",
    "fold_results",
    "validation_method",
}

if not required_metrics.issubset(metrics.keys()):
    st.error(
        f"Invalid metrics returned by forecasting model. "
        f"Received: {list(metrics.keys())}"
    )
    st.stop()


st.subheader("Model Comparison")

st.success(f"Best Performing Model: {metrics['selected_model']}")

st.caption(f"Validation Method: {metrics['validation_method']}")

model_comparison = metrics["model_comparison"].copy()

comparison_col1, comparison_col2 = st.columns(2)

with comparison_col1:
    st.plotly_chart(
        px.bar(
            model_comparison,
            x="Model",
            y="MAE",
            color="Model",
            title="Mean Absolute Error Comparison",
            text="MAE",
        ),
        use_container_width=True,
    )

with comparison_col2:
    st.plotly_chart(
        px.bar(
            model_comparison,
            x="Model",
            y="RMSE",
            color="Model",
            title="Root Mean Squared Error Comparison",
            text="RMSE",
        ),
        use_container_width=True,
    )


comparison_col3, comparison_col4 = st.columns(2)

with comparison_col3:
    st.plotly_chart(
        px.bar(
            model_comparison,
            x="Model",
            y="R2 Score",
            color="Model",
            title="R² Score Comparison",
            text="R2 Score",
        ),
        use_container_width=True,
    )

with comparison_col4:
    st.plotly_chart(
        px.bar(
            model_comparison,
            x="Model",
            y="Training Time (seconds)",
            color="Model",
            title="Average Training Time Comparison",
            text="Training Time (seconds)",
        ),
        use_container_width=True,
    )


st.subheader("Detailed Model Comparison")

st.dataframe(
    model_comparison,
    use_container_width=True,
    hide_index=True,
)

st.info(
    "The best model is selected using the lowest average walk-forward "
    "validation MAE, with RMSE used as a secondary criterion."
)


st.markdown("---")

st.subheader("Walk-Forward Validation Analysis")

fold_results = metrics["fold_results"].copy()

if fold_results.empty:
    st.warning("No fold validation results are available.")
else:
    fold_col1, fold_col2, fold_col3 = st.columns(3)

    fold_col1.metric(
        "Validation Folds",
        fold_results["Fold"].nunique(),
    )

    fold_col2.metric(
        "Models Evaluated",
        fold_results["Model"].nunique(),
    )

    fold_col3.metric(
        "Total Model Evaluations",
        len(fold_results),
    )

    st.markdown("### MAE Across Validation Folds")

    st.plotly_chart(
        px.line(
            fold_results,
            x="Fold",
            y="MAE",
            color="Model",
            markers=True,
            title="Model MAE Across Validation Folds",
        ),
        use_container_width=True,
    )

    st.markdown("### RMSE Across Validation Folds")

    st.plotly_chart(
        px.line(
            fold_results,
            x="Fold",
            y="RMSE",
            color="Model",
            markers=True,
            title="Model RMSE Across Validation Folds",
        ),
        use_container_width=True,
    )

    st.markdown("### R² Score Across Validation Folds")

    st.plotly_chart(
        px.line(
            fold_results,
            x="Fold",
            y="R2 Score",
            color="Model",
            markers=True,
            title="Model R² Score Across Validation Folds",
        ),
        use_container_width=True,
    )

    st.markdown("### Model Stability")

    stability = (
        fold_results.groupby("Model")
        .agg(
            Average_MAE=("MAE", "mean"),
            MAE_Std_Dev=("MAE", "std"),
            Average_RMSE=("RMSE", "mean"),
            RMSE_Std_Dev=("RMSE", "std"),
            Average_R2=("R2 Score", "mean"),
            MAE_Min=("MAE", "min"),
            MAE_Max=("MAE", "max"),
        )
        .reset_index()
    )

    stability.columns = [
        "Model",
        "Average MAE",
        "MAE Standard Deviation",
        "Average RMSE",
        "RMSE Standard Deviation",
        "Average R²",
        "Minimum MAE",
        "Maximum MAE",
    ]

    st.dataframe(
        stability.round(3),
        use_container_width=True,
        hide_index=True,
    )

    st.caption(
        "Lower MAE standard deviation indicates more consistent "
        "MAE performance across the validation folds."
    )

    st.markdown("### Individual Fold Results")

    st.dataframe(
        fold_results.round(3),
        use_container_width=True,
        hide_index=True,
    )


st.markdown("---")

st.subheader("Selected Model Performance")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Selected Model", metrics["selected_model"])
col2.metric("MAE", round(metrics["mae"], 3))
col3.metric("RMSE", round(metrics["rmse"], 3))
col4.metric("R² Score", round(metrics["r2"], 3))
col5.metric("Prediction Bias", round(metrics["bias"], 3))


st.subheader("Model Evaluation")

st.metric("Performance Classification", metrics["performance"])

if metrics["performance"] == "Excellent":
    st.success("Low average prediction error on the test dataset.")
elif metrics["performance"] == "Good":
    st.info("The model demonstrates relatively good test performance.")
elif metrics["performance"] == "Moderate":
    st.warning("The model has moderate prediction error.")
else:
    st.error("The model needs further improvement.")

if metrics["bias"] > 0:
    st.write(
        f"The model overpredicts AQI by approximately "
        f"{metrics['bias']:.2f} points on average."
    )
elif metrics["bias"] < 0:
    st.write(
        f"The model underpredicts AQI by approximately "
        f"{abs(metrics['bias']):.2f} points on average."
    )
else:
    st.write("The model has approximately zero average prediction bias.")

if metrics["r2"] < 0:
    st.warning(
        "Negative R² indicates performance worse than the "
        "test-set mean baseline."
    )


st.markdown("---")

st.subheader("Prediction Uncertainty")

col1, col2 = st.columns(2)

col1.metric(
    "Approximate Prediction Interval",
    f"{metrics['interval_level']}%",
)

col2.metric(
    "Base Interval Radius",
    f"±{metrics['interval_radius']:.2f} AQI",
)

st.info(
    "The prediction interval is an approximate range based on historical "
    "test-set prediction errors. It is not a guaranteed confidence interval. "
    "The uncertainty range expands with the forecast horizon."
)

st.info(
    "Forecasts are experimental model estimates, not official AQI readings."
)


st.markdown("---")

st.subheader("Actual vs Predicted AQI")

st.plotly_chart(
    create_actual_vs_predicted_chart(comparison),
    use_container_width=True,
)


st.subheader("Forecast Error Analysis")

st.plotly_chart(
    create_forecast_error_chart(comparison),
    use_container_width=True,
)


st.markdown("---")

st.subheader(f"Next {forecast_days} Days AQI Forecast")

st.plotly_chart(
    create_future_forecast_chart(df, forecast),
    use_container_width=True,
)


st.subheader("Forecast Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Forecast AQI",
    round(risk_summary["average_aqi"], 2),
)

col2.metric(
    "Maximum Forecast AQI",
    round(risk_summary["maximum_aqi"], 2),
)

col3.metric(
    "Minimum Forecast AQI",
    round(risk_summary["minimum_aqi"], 2),
)


st.markdown("---")

st.subheader("AQI Risk Assessment")

col1, col2, col3, col4 = st.columns(4)

col1.metric("High Risk Days", risk_summary["high_risk_days"])
col2.metric("Moderate Risk Days", risk_summary["moderate_risk_days"])
col3.metric("Safe Days", risk_summary["safe_days"])
col4.metric("Severe Days", risk_summary["severe_days"])


st.markdown("### Peak Pollution Risk")

st.write(
    f"**Predicted Peak Date:** "
    f"{pd.to_datetime(risk_summary['peak_date']).strftime('%d %b %Y')}"
)

st.write(f"**Peak AQI Category:** {risk_summary['peak_category']}")
st.write(f"**Peak Risk Level:** {risk_summary['peak_risk']}")


if risk_summary["severe_days"] > 0:
    st.error(
        f"{risk_summary['severe_days']} forecast day(s) are classified "
        "as Severe. Review the predicted dates and take appropriate precautions."
    )
elif risk_summary["high_risk_days"] > 0:
    st.warning(
        f"{risk_summary['high_risk_days']} forecast day(s) are classified "
        "as High Risk or above."
    )
elif risk_summary["moderate_risk_days"] > 0:
    st.info(
        "Moderate pollution risk is predicted during part of the forecast period."
    )
else:
    st.success("No forecast days exceed the Moderate AQI risk threshold.")


st.markdown("---")

st.subheader("Forecast AQI Category Distribution")

category_counts = (
    risk_forecast["AQI Category"]
    .value_counts()
    .rename_axis("AQI Category")
    .reset_index(name="Number of Days")
)

category_chart = px.bar(
    category_counts,
    x="AQI Category",
    y="Number of Days",
    color="AQI Category",
    title="Predicted AQI Category Distribution",
    text="Number of Days",
)

category_chart.update_layout(
    showlegend=False,
    xaxis_title="AQI Category",
    yaxis_title="Number of Forecast Days",
)

st.plotly_chart(
    category_chart,
    use_container_width=True,
)


st.subheader("Forecast Risk Level Distribution")

risk_counts = (
    risk_forecast["Risk Level"]
    .value_counts()
    .rename_axis("Risk Level")
    .reset_index(name="Number of Days")
)

risk_chart = px.bar(
    risk_counts,
    x="Risk Level",
    y="Number of Days",
    color="Risk Level",
    title="Predicted Health Risk Distribution",
    text="Number of Days",
)

risk_chart.update_layout(
    xaxis_title="Risk Level",
    yaxis_title="Number of Forecast Days",
)

st.plotly_chart(
    risk_chart,
    use_container_width=True,
)


st.markdown("---")

st.subheader("Daily Health Recommendations")

for _, row in risk_forecast.iterrows():
    forecast_date = pd.to_datetime(row["date"]).strftime("%d %b %Y")

    with st.expander(
        f"{forecast_date} | AQI {row['predicted_aqi']:.2f} | "
        f"{row['Risk Level']} Risk"
    ):
        st.write(f"**AQI Category:** {row['AQI Category']}")
        st.write(f"**Risk Level:** {row['Risk Level']}")
        st.write(f"**Alert:** {row['Alert']}")
        st.write(
            f"**Health Recommendation:** "
            f"{row['Health Recommendation']}"
        )


st.markdown("---")

st.subheader("Detailed Forecast")

display_df = risk_forecast.copy()

display_df["date"] = pd.to_datetime(
    display_df["date"]
).dt.strftime("%d %b %Y")

for column in ["predicted_aqi", "lower_aqi", "upper_aqi"]:
    display_df[column] = display_df[column].round(2)

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True,
)


st.markdown("---")

st.subheader("Export Forecast")

csv_data = risk_forecast.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download AQI Forecast and Risk Report CSV",
    data=csv_data,
    file_name=f"AtmoSync_AQI_Risk_Forecast_{forecast_days}_Days.csv",
    mime="text/csv",
)


st.markdown("---")

st.caption(
    "AtmoSync | India Environmental Intelligence & Monitoring System"
)

st.caption(
    "Forecasts are experimental estimates and should not replace "
    "official AQI measurements or professional health guidance."
)
