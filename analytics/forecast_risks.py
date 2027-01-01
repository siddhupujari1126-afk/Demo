
import pandas as pd


def classify_aqi(aqi):

    if aqi <= 50:
        return "Good"

    elif aqi <= 100:
        return "Satisfactory"

    elif aqi <= 200:
        return "Moderate"

    elif aqi <= 300:
        return "Poor"

    elif aqi <= 400:
        return "Very Poor"

    return "Severe"


def classify_risk(aqi):

    if aqi <= 50:
        return "Low"

    elif aqi <= 100:
        return "Low"

    elif aqi <= 200:
        return "Moderate"

    elif aqi <= 300:
        return "High"

    elif aqi <= 400:
        return "Very High"

    return "Severe"


def generate_health_recommendation(aqi):

    if aqi <= 50:
        return (
            "Air quality is good. Normal outdoor activities "
            "can continue."
        )

    elif aqi <= 100:
        return (
            "Generally acceptable air quality. Sensitive "
            "individuals should monitor symptoms."
        )

    elif aqi <= 200:
        return (
            "Sensitive individuals should reduce prolonged "
            "or strenuous outdoor activities."
        )

    elif aqi <= 300:
        return (
            "Avoid prolonged outdoor exertion. Children, older "
            "adults and people with respiratory or heart conditions "
            "should take extra precautions."
        )

    elif aqi <= 400:
        return (
            "Avoid outdoor physical exertion where possible. "
            "Keep windows closed during high-pollution periods "
            "and follow local health advisories."
        )

    return (
        "Severe air pollution conditions. Avoid outdoor exposure "
        "as much as possible and follow official health advisories."
    )


def generate_forecast_alert(aqi):

    if aqi <= 100:
        return "No significant alert"

    elif aqi <= 200:
        return "Moderate pollution advisory"

    elif aqi <= 300:
        return "High pollution warning"

    elif aqi <= 400:
        return "Very high pollution warning"

    return "Severe pollution emergency alert"


def analyze_forecast_risk(forecast_df):

    if forecast_df.empty:
        raise ValueError("Forecast dataset is empty.")

    if "predicted_aqi" not in forecast_df.columns:
        raise ValueError(
            "Forecast dataset must contain predicted_aqi."
        )

    result = forecast_df.copy()

    result["predicted_aqi"] = pd.to_numeric(
        result["predicted_aqi"],
        errors="coerce"
    )

    if result["predicted_aqi"].isna().any():
        raise ValueError(
            "Forecast contains missing or invalid AQI predictions."
        )

    if (
        (result["predicted_aqi"] < 0).any()
        or (result["predicted_aqi"] > 500).any()
    ):
        raise ValueError(
            "Predicted AQI values must be between 0 and 500."
        )

    result["AQI Category"] = (
        result["predicted_aqi"].apply(classify_aqi)
    )

    result["Risk Level"] = (
        result["predicted_aqi"].apply(classify_risk)
    )

    result["Alert"] = (
        result["predicted_aqi"].apply(generate_forecast_alert)
    )

    result["Health Recommendation"] = (
        result["predicted_aqi"].apply(
            generate_health_recommendation
        )
    )

    total_days = len(result)

    high_risk_days = int(
        (result["predicted_aqi"] > 200).sum()
    )

    moderate_risk_days = int(
        (
            (result["predicted_aqi"] > 100)
            & (result["predicted_aqi"] <= 200)
        ).sum()
    )

    safe_days = int(
        (result["predicted_aqi"] <= 100).sum()
    )

    severe_days = int(
        (result["predicted_aqi"] > 300).sum()
    )

    maximum_aqi = float(result["predicted_aqi"].max())

    average_aqi = float(result["predicted_aqi"].mean())

    peak_day = result.loc[
        result["predicted_aqi"].idxmax()
    ]

    summary = {
        "total_days": total_days,
        "average_aqi": round(average_aqi, 2),
        "maximum_aqi": round(maximum_aqi, 2),
        "minimum_aqi": round(
            float(result["predicted_aqi"].min()), 2
        ),
        "high_risk_days": high_risk_days,
        "moderate_risk_days": moderate_risk_days,
        "safe_days": safe_days,
        "severe_days": severe_days,
        "peak_date": peak_day["date"],
        "peak_category": peak_day["AQI Category"],
        "peak_risk": peak_day["Risk Level"],
    }

    return result, summary
