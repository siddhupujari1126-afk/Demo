
import streamlit as st
import pandas as pd
import plotly.express as px

from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data

from analytics.forecasting import train_aqi_forecasting_model

from analytics.forecast_monitor import (
    generate_monitoring_report,
    evaluate_retraining_requirement,
)


st.set_page_config(
    page_title="Forecast Monitoring | AtmoSync",
    page_icon="📊",
    layout="wide",
)

st.title("Forecast Accuracy Monitoring")
st.caption("Model Performance, Prediction Errors and Drift Detection")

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


with st.spinner("Training forecasting model and preparing monitoring data..."):
    try:
        model, metrics, evaluation = train_aqi_forecasting_model(df)

        monitoring_report = generate_monitoring_report(evaluation)

        monitoring_metrics = monitoring_report["metrics"]
        rolling_data = monitoring_report["rolling_accuracy"]
        drift = monitoring_report["drift"]

        retraining = evaluate_retraining_requirement(drift)

    except Exception as e:
        st.error(f"Unable to generate monitoring report: {e}")
        st.stop()


st.info(
    "Monitoring currently uses the chronological historical holdout "
    "predictions. It does not yet represent continuously collected live "
    "prediction outcomes."
)


st.subheader("Monitoring Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Evaluation Records",
    monitoring_metrics["records"],
)

col2.metric(
    "Current MAE",
    round(monitoring_metrics["mae"], 2),
)

col3.metric(
    "Current RMSE",
    round(monitoring_metrics["rmse"], 2),
)

col4.metric(
    "Prediction Bias",
    round(monitoring_metrics["bias"], 2),
)


st.markdown("---")

st.subheader("Model Information")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Selected Forecasting Model",
        metrics["selected_model"],
    )

with col2:
    st.metric(
        "Model Performance",
        metrics["performance"],
    )


st.markdown("---")

st.subheader("Model Drift Detection")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Drift Status",
    drift["status"],
)

col2.metric(
    "Baseline MAE",
    round(drift["baseline_mae"], 2),
)

col3.metric(
    "Recent MAE",
    round(drift["recent_mae"], 2),
)


st.write(
    f"**Recent Error Degradation Ratio:** "
    f"{drift['degradation_ratio']:.2f}x"
)

st.write(
    f"**Configured Drift Threshold:** "
    f"{drift['threshold']:.2f}x"
)

st.write(
    f"**Recent Evaluation Window:** "
    f"{drift['window']} records"
)

if drift["drift_detected"]:
    st.error(
        "Prediction error has increased beyond the configured "
        "drift threshold."
    )
else:
    st.success(
        "No significant recent prediction error increase was detected."
    )

st.info(drift["recommendation"])


st.markdown("---")

st.subheader("Retraining Recommendation")

if retraining["retraining_recommended"]:
    st.warning(
        "Model retraining is recommended based on the current "
        "historical evaluation."
    )
else:
    st.success(
        "Model retraining is not currently recommended by the "
        "configured drift rule."
    )

st.write(retraining["reason"])

st.caption(
    "This is a recommendation only. The system does not automatically "
    "retrain or replace the deployed forecasting model."
)


st.markdown("---")

st.subheader("Rolling Prediction Accuracy")

st.plotly_chart(
    px.line(
        rolling_data,
        x="date",
        y="rolling_mae",
        title="7-Record Rolling Mean Absolute Error",
        markers=True,
    ),
    use_container_width=True,
)

st.plotly_chart(
    px.line(
        rolling_data,
        x="date",
        y="rolling_rmse",
        title="7-Record Rolling Root Mean Squared Error",
        markers=True,
    ),
    use_container_width=True,
)

st.plotly_chart(
    px.line(
        rolling_data,
        x="date",
        y="rolling_bias",
        title="7-Record Rolling Prediction Bias",
        markers=True,
    ),
    use_container_width=True,
)


st.markdown("---")

st.subheader("Actual vs Predicted AQI")

evaluation_chart = px.line(
    monitoring_report["monitoring_data"],
    x="date",
    y=["actual_aqi", "predicted_aqi"],
    title="Historical Actual AQI vs Model Predictions",
)

evaluation_chart.update_layout(
    xaxis_title="Date",
    yaxis_title="AQI",
    legend_title="Measurement",
    hovermode="x unified",
)

st.plotly_chart(
    evaluation_chart,
    use_container_width=True,
)


st.markdown("---")

st.subheader("Prediction Error Analysis")

error_chart = px.bar(
    monitoring_report["monitoring_data"],
    x="date",
    y="prediction_error",
    title="Prediction Error Over Time",
)

error_chart.add_hline(
    y=0,
    line_dash="dash",
)

error_chart.update_layout(
    xaxis_title="Date",
    yaxis_title="Prediction Error",
)

st.plotly_chart(
    error_chart,
    use_container_width=True,
)


st.markdown("---")

st.subheader("Monitoring Data")

display_data = monitoring_report["monitoring_data"].copy()

display_data["date"] = pd.to_datetime(
    display_data["date"]
).dt.strftime("%d %b %Y")

display_data = display_data.round(2)

st.dataframe(
    display_data,
    use_container_width=True,
    hide_index=True,
)


st.markdown("---")

st.subheader("Download Monitoring Report")

monitoring_csv = monitoring_report["monitoring_data"].to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Monitoring Data CSV",
    data=monitoring_csv,
    file_name="AtmoSync_Forecast_Monitoring.csv",
    mime="text/csv",
)


summary_df = pd.DataFrame([
    {
        "Metric": "Selected Model",
        "Value": metrics["selected_model"],
    },
    {
        "Metric": "Evaluation Records",
        "Value": monitoring_metrics["records"],
    },
    {
        "Metric": "MAE",
        "Value": monitoring_metrics["mae"],
    },
    {
        "Metric": "RMSE",
        "Value": monitoring_metrics["rmse"],
    },
    {
        "Metric": "Bias",
        "Value": monitoring_metrics["bias"],
    },
    {
        "Metric": "Baseline MAE",
        "Value": drift["baseline_mae"],
    },
    {
        "Metric": "Recent MAE",
        "Value": drift["recent_mae"],
    },
    {
        "Metric": "Drift Status",
        "Value": drift["status"],
    },
    {
        "Metric": "Retraining Recommended",
        "Value": retraining["retraining_recommended"],
    },
])

summary_csv = summary_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Monitoring Summary CSV",
    data=summary_csv,
    file_name="AtmoSync_Monitoring_Summary.csv",
    mime="text/csv",
)


st.markdown("---")

st.caption(
    "AtmoSync | India Environmental Intelligence & Monitoring System"
)

st.caption(
    "Monitoring results are based on historical holdout evaluation "
    "and should not be interpreted as real-time production monitoring."
)
