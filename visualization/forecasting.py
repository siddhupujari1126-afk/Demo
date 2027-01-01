
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)


FEATURE_COLUMNS = [
    "lag_1",
    "lag_7",
    "lag_14",
    "rolling_mean_7",
    "month",
    "day_of_year",
    "day_of_week",
]


def prepare_aqi_features(df):

    data = df[["date", "AQI"]].copy()

    data["date"] = pd.to_datetime(data["date"])
    data["AQI"] = pd.to_numeric(
        data["AQI"], errors="coerce"
    )

    data = data.dropna(subset=["date", "AQI"])
    data = data.sort_values("date")
    data = data.drop_duplicates(subset=["date"], keep="last")
    data = data.reset_index(drop=True)

    data["lag_1"] = data["AQI"].shift(1)
    data["lag_7"] = data["AQI"].shift(7)
    data["lag_14"] = data["AQI"].shift(14)

    data["rolling_mean_7"] = (
        data["AQI"].shift(1).rolling(window=7).mean()
    )

    data["month"] = data["date"].dt.month
    data["day_of_year"] = data["date"].dt.dayofyear
    data["day_of_week"] = data["date"].dt.dayofweek

    data = data.dropna().reset_index(drop=True)

    return data


def train_aqi_forecasting_model(df):

    data = prepare_aqi_features(df)

    if len(data) < 100:
        raise ValueError(
            "At least 100 valid feature records are required."
        )

    X = data[FEATURE_COLUMNS]
    y = data["AQI"]

    split_index = int(len(data) * 0.8)

    X_train = X.iloc[:split_index]
    X_test = X.iloc[split_index:]

    y_train = y.iloc[:split_index]
    y_test = y.iloc[split_index:]

    if len(X_test) == 0:
        raise ValueError("Insufficient test records.")

    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=12,
        min_samples_split=5,
        random_state=42,
        n_jobs=-1,
    )

    # Train on historical training records
    model.fit(X_train, y_train)

    # Evaluate on unseen chronological test records
    predictions = model.predict(X_test)

    mae = float(mean_absolute_error(y_test, predictions))

    rmse = float(
        np.sqrt(mean_squared_error(y_test, predictions))
    )

    r2 = float(r2_score(y_test, predictions))

    bias = float(np.mean(predictions - y_test.to_numpy()))

    # Performance interpretation
    if mae <= 10:
        performance = "Excellent"
    elif mae <= 20:
        performance = "Good"
    elif mae <= 30:
        performance = "Moderate"
    else:
        performance = "Needs Improvement"

    # Retrain final model on all available records
    model.fit(X, y)

    metrics = {
        "mae": round(mae, 2),
        "rmse": round(rmse, 2),
        "r2": round(r2, 3),
        "bias": round(bias, 2),
        "performance": performance,
    }

    actual_vs_predicted = pd.DataFrame({
        "date": data["date"].iloc[split_index:].values,
        "actual_aqi": y_test.to_numpy(),
        "predicted_aqi": predictions,
    })

    return model, metrics, actual_vs_predicted


def forecast_future_aqi(df, model, days=7):

    if days < 1 or days > 30:
        raise ValueError(
            "Forecast period must be between 1 and 30 days."
        )

    historical = df[["date", "AQI"]].copy()

    historical["date"] = pd.to_datetime(historical["date"])
    historical["AQI"] = pd.to_numeric(
        historical["AQI"], errors="coerce"
    )

    historical = historical.dropna()
    historical = historical.sort_values("date")
    historical = historical.drop_duplicates(
        subset=["date"], keep="last"
    )

    historical = historical.reset_index(drop=True)

    if len(historical) < 14:
        raise ValueError(
            "At least 14 historical AQI records are required."
        )

    aqi_values = historical["AQI"].tolist()
    last_date = historical["date"].max()

    forecasts = []

    for i in range(1, days + 1):

        forecast_date = last_date + pd.Timedelta(days=i)

        features = pd.DataFrame([{
            "lag_1": aqi_values[-1],
            "lag_7": aqi_values[-7],
            "lag_14": aqi_values[-14],
            "rolling_mean_7": np.mean(aqi_values[-7:]),
            "month": forecast_date.month,
            "day_of_year": forecast_date.dayofyear,
            "day_of_week": forecast_date.dayofweek,
        }])

        prediction = float(model.predict(features)[0])

        prediction = float(np.clip(prediction, 0, 500))

        forecasts.append({
            "date": forecast_date,
            "predicted_aqi": round(prediction, 2),
        })

        aqi_values.append(prediction)

    return pd.DataFrame(forecasts)
