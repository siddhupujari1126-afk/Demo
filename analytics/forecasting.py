
import time
import numpy as np
import pandas as pd

from sklearn.base import clone
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import TimeSeriesSplit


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
    required_columns = {"date", "AQI"}
    missing_columns = required_columns.difference(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    data = df[["date", "AQI"]].copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data["AQI"] = pd.to_numeric(data["AQI"], errors="coerce")

    data = data.dropna(subset=["date", "AQI"])
    data = data.drop_duplicates(subset=["date"], keep="last")
    data = data.sort_values("date").reset_index(drop=True)

    if data.empty:
        raise ValueError("No valid historical AQI records are available.")

    data["lag_1"] = data["AQI"].shift(1)
    data["lag_7"] = data["AQI"].shift(7)
    data["lag_14"] = data["AQI"].shift(14)
    data["rolling_mean_7"] = data["AQI"].shift(1).rolling(window=7).mean()

    data["month"] = data["date"].dt.month
    data["day_of_year"] = data["date"].dt.dayofyear
    data["day_of_week"] = data["date"].dt.dayofweek

    data = data.dropna(subset=FEATURE_COLUMNS)
    data = data.reset_index(drop=True)

    if data.empty:
        raise ValueError("Insufficient historical data to create AQI features.")

    return data


def get_forecasting_models():
    models = {
        "Random Forest": RandomForestRegressor(
            n_estimators=200,
            max_depth=12,
            min_samples_split=5,
            random_state=42,
            n_jobs=-1,
        ),
        "Gradient Boosting": GradientBoostingRegressor(
            n_estimators=200,
            learning_rate=0.05,
            max_depth=3,
            min_samples_split=5,
            loss="squared_error",
            random_state=42,
        ),
    }

    try:
        from xgboost import XGBRegressor

        models["XGBoost"] = XGBRegressor(
            n_estimators=200,
            max_depth=4,
            learning_rate=0.05,
            subsample=0.8,
            colsample_bytree=0.8,
            objective="reg:squarederror",
            random_state=42,
            n_jobs=-1,
            verbosity=0,
        )
    except Exception:
        pass

    return models


def _calculate_metrics(actual, predicted):
    actual = np.asarray(actual, dtype=float)
    predicted = np.asarray(predicted, dtype=float)

    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))

    if len(actual) >= 2:
        r2 = r2_score(actual, predicted)
    else:
        r2 = float("nan")

    bias = float(np.mean(predicted - actual))

    return {
        "mae": float(mae),
        "rmse": float(rmse),
        "r2": float(r2),
        "bias": bias,
    }


def compare_aqi_forecasting_models(df):
    data = prepare_aqi_features(df)

    if len(data) < 100:
        raise ValueError(
            "At least 100 valid feature records are required "
            "for walk-forward model validation."
        )

    X = data[FEATURE_COLUMNS]
    y = data["AQI"]

    splitter = TimeSeriesSplit(n_splits=5)

    fold_results = []
    model_results = {}

    for model_name in get_forecasting_models():
        model_results[model_name] = {
            "mae": [],
            "rmse": [],
            "r2": [],
            "training_time": [],
        }

    for fold_number, (train_indices, validation_indices) in enumerate(
        splitter.split(X),
        start=1,
    ):
        X_train = X.iloc[train_indices]
        X_validation = X.iloc[validation_indices]

        y_train = y.iloc[train_indices]
        y_validation = y.iloc[validation_indices]

        for model_name in model_results:
            model = get_forecasting_models()[model_name]

            start_time = time.perf_counter()
            model.fit(X_train, y_train)
            training_time = time.perf_counter() - start_time

            predictions = model.predict(X_validation)
            fold_metrics = _calculate_metrics(
                y_validation,
                predictions,
            )

            model_results[model_name]["mae"].append(
                fold_metrics["mae"]
            )
            model_results[model_name]["rmse"].append(
                fold_metrics["rmse"]
            )
            model_results[model_name]["r2"].append(
                fold_metrics["r2"]
            )
            model_results[model_name]["training_time"].append(
                training_time
            )

            fold_results.append({
                "Fold": fold_number,
                "Model": model_name,
                "MAE": fold_metrics["mae"],
                "RMSE": fold_metrics["rmse"],
                "R2 Score": fold_metrics["r2"],
                "Training Time (seconds)": training_time,
                "Training Records": len(train_indices),
                "Validation Records": len(validation_indices),
            })

    comparison_rows = []

    for model_name, results in model_results.items():
        comparison_rows.append({
            "Model": model_name,
            "MAE": float(np.mean(results["mae"])),
            "RMSE": float(np.mean(results["rmse"])),
            "R2 Score": float(np.mean(results["r2"])),
            "Training Time (seconds)": float(
                np.mean(results["training_time"])
            ),
            "Validation Folds": len(results["mae"]),
        })

    comparison_df = pd.DataFrame(comparison_rows)

    comparison_df = comparison_df.sort_values(
        by=["MAE", "RMSE"],
        ascending=True,
    ).reset_index(drop=True)

    best_model_name = comparison_df.iloc[0]["Model"]

    split_index = int(len(data) * 0.8)

    X_train = X.iloc[:split_index]
    X_test = X.iloc[split_index:]

    y_train = y.iloc[:split_index]
    y_test = y.iloc[split_index:]

    if X_test.empty:
        raise ValueError("Insufficient test records for model evaluation.")

    selected_model = get_forecasting_models()[best_model_name]
    selected_model.fit(X_train, y_train)

    test_predictions = selected_model.predict(X_test)

    evaluation = pd.DataFrame({
        "date": data.iloc[split_index:]["date"].values,
        "actual_aqi": y_test.values,
        "predicted_aqi": test_predictions,
    })

    holdout_metrics = _calculate_metrics(
        y_test,
        test_predictions,
    )

    absolute_errors = np.abs(
        evaluation["actual_aqi"] - evaluation["predicted_aqi"]
    )

    interval_radius = max(
        1.0,
        float(np.quantile(absolute_errors, 0.90)),
    )

    final_model = clone(
        get_forecasting_models()[best_model_name]
    )
    final_model.fit(X, y)

    return {
        "best_model": final_model,
        "best_model_name": best_model_name,
        "comparison": comparison_df,
        "evaluation": evaluation,
        "fold_results": pd.DataFrame(fold_results),
        "interval_radius": interval_radius,
        "interval_level": 90,
        "validation_method": "5-fold expanding-window walk-forward validation",
        "metrics": {
            "mae": holdout_metrics["mae"],
            "rmse": holdout_metrics["rmse"],
            "r2": holdout_metrics["r2"],
            "bias": holdout_metrics["bias"],
            "interval_radius": interval_radius,
            "interval_level": 90,
        },
    }


def train_aqi_forecasting_model(df):
    result = compare_aqi_forecasting_models(df)

    metrics = result["metrics"]

    if metrics["mae"] <= 10:
        performance = "Excellent"
    elif metrics["mae"] <= 20:
        performance = "Good"
    elif metrics["mae"] <= 35:
        performance = "Moderate"
    else:
        performance = "Needs Improvement"

    metrics["performance"] = performance
    metrics["selected_model"] = result["best_model_name"]
    metrics["model_comparison"] = result["comparison"]
    metrics["fold_results"] = result["fold_results"]
    metrics["validation_method"] = result["validation_method"]

    return (
        result["best_model"],
        metrics,
        result["evaluation"],
    )


def forecast_future_aqi(df, model, days=7, interval_radius=0):
    if not isinstance(days, int) or days < 1 or days > 30:
        raise ValueError("Forecast horizon must be between 1 and 30 days.")

    if model is None:
        raise ValueError("A trained forecasting model is required.")

    data = df[["date", "AQI"]].copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data["AQI"] = pd.to_numeric(data["AQI"], errors="coerce")

    data = data.dropna(subset=["date", "AQI"])
    data = data.drop_duplicates(subset=["date"], keep="last")
    data = data.sort_values("date").reset_index(drop=True)

    if len(data) < 14:
        raise ValueError(
            "At least 14 valid historical AQI records are required."
        )

    if not np.isfinite(interval_radius) or interval_radius < 0:
        raise ValueError("Interval radius must be a non-negative number.")

    historical_values = data["AQI"].astype(float).tolist()
    last_date = data["date"].max()

    forecasts = []

    for step in range(1, days + 1):
        forecast_date = last_date + pd.Timedelta(days=step)

        features = pd.DataFrame([{
            "lag_1": historical_values[-1],
            "lag_7": historical_values[-7],
            "lag_14": historical_values[-14],
            "rolling_mean_7": float(
                np.mean(historical_values[-7:])
            ),
            "month": forecast_date.month,
            "day_of_year": forecast_date.dayofyear,
            "day_of_week": forecast_date.dayofweek,
        }], columns=FEATURE_COLUMNS)

        predicted_aqi = float(model.predict(features)[0])

        if not np.isfinite(predicted_aqi):
            raise ValueError("The forecasting model returned an invalid prediction.")

        predicted_aqi = max(0.0, predicted_aqi)

        uncertainty = float(interval_radius) * np.sqrt(step)

        lower_aqi = max(0.0, predicted_aqi - uncertainty)
        upper_aqi = predicted_aqi + uncertainty

        forecasts.append({
            "date": forecast_date,
            "predicted_aqi": predicted_aqi,
            "lower_aqi": lower_aqi,
            "upper_aqi": upper_aqi,
        })

        historical_values.append(predicted_aqi)

    return pd.DataFrame(forecasts)
