
import pandas as pd

from analytics.environmental_insights import (
    generate_environmental_insights,
)


def test_environmental_insights():

    df = pd.DataFrame({
        "date": pd.date_range("2023-01-01", periods=10, freq="180D"),
        "AQI": [80, 90, 100, 110, 120, 130, 140, 150, 160, 170],
        "AQI_category": ["Moderate"] * 10,
        "AQI_main_pollutant": ["PM10", "PM2.5"] * 5,
        "temp_mean_C": [25, 26, 27, 28, 29, 30, 31, 32, 33, 34],
    })

    insights = generate_environmental_insights(df)

    assert isinstance(insights, list)
    assert len(insights) >= 4
    assert any("average AQI" in item for item in insights)

    print("All environmental insights tests passed!")


def test_empty_dataframe():

    df = pd.DataFrame()

    insights = generate_environmental_insights(df)

    assert len(insights) == 1

    print("Empty dataset test passed!")


if __name__ == "__main__":
    test_environmental_insights()
    test_empty_dataframe()
