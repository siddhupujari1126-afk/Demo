
import pandas as pd

from analytics.forecast_risks import (
    classify_aqi,
    classify_risk,
    analyze_forecast_risk,
)


def test_aqi_classification():

    assert classify_aqi(35) == "Good"
    assert classify_aqi(75) == "Satisfactory"
    assert classify_aqi(150) == "Moderate"
    assert classify_aqi(250) == "Poor"
    assert classify_aqi(350) == "Very Poor"
    assert classify_aqi(450) == "Severe"


def test_risk_classification():

    assert classify_risk(35) == "Low"
    assert classify_risk(150) == "Moderate"
    assert classify_risk(250) == "High"
    assert classify_risk(350) == "Very High"
    assert classify_risk(450) == "Severe"


def test_forecast_risk_analysis():

    forecast = pd.DataFrame({
        "date": pd.date_range(
            "2027-01-02",
            periods=5,
            freq="D"
        ),
        "predicted_aqi": [45, 85, 150, 250, 350],
    })

    result, summary = analyze_forecast_risk(forecast)

    assert len(result) == 5
    assert summary["total_days"] == 5
    assert summary["safe_days"] == 2
    assert summary["moderate_risk_days"] == 1
    assert summary["high_risk_days"] == 2
    assert summary["severe_days"] == 1


def test_invalid_aqi():

    forecast = pd.DataFrame({
        "date": ["2027-01-02"],
        "predicted_aqi": [600],
    })

    try:
        analyze_forecast_risk(forecast)
        assert False, "Expected ValueError"

    except ValueError:
        assert True
