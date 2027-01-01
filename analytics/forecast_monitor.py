
import numpy as np
import pandas as pd

from sklearn.metrics import mean_absolute_error, mean_squared_error


REQUIRED_COLUMNS = [
    "date",
    "actual_aqi",
    "predicted_aqi",
]


def prepare_monitoring_data(df):
    missing = set(REQUIRED_COLUMNS).difference(df.columns)

    if missing:
        raise ValueError(
            f"Missing monitoring columns: {sorted(missing)}"
        )

    data = df[REQUIRED_COLUMNS].copy()

    data["date"] = pd.to_datetime(
        data["date"],
        errors="coerce",
    )

    data["actual_aqi"] = pd.to_numeric(
        data["actual_aqi"],
        errors="coerce",
    )

    data["predicted_aqi"] = pd.to_numeric(
        data["predicted_aqi"],
        errors="coerce",
    )

    data = data.replace(
        [np.inf, -np.inf],
        np.nan,
    )

    data = data.dropna(
        subset=REQUIRED_COLUMNS
    )

    data = data.sort_values("date")
    data = data.drop_duplicates(
        subset=["date"],
        keep="last",
    )

    data["prediction_error"] = (
        data["predicted_aqi"] - data["actual_aqi"]
    )

    data["absolute_error"] = (
        data["prediction_error"].abs()
    )

    data["squared_error"] = (
        data["prediction_error"] ** 2
    )

    return data.reset_index(drop=True)


def calculate_monitoring_metrics(df):
    data = prepare_monitoring_data(df)

    if data.empty:
        raise ValueError(
            "No valid actual and predicted AQI records available."
        )

    actual = data["actual_aqi"]
    predicted = data["predicted_aqi"]

    return {
        "records": len(data),
        "mae": float(
            mean_absolute_error(actual, predicted)
        ),
        "rmse": float(
            np.sqrt(mean_squared_error(actual, predicted))
        ),
        "bias": float(
            np.mean(predicted - actual)
        ),
        "maximum_absolute_error": float(
            data["absolute_error"].max()
        ),
        "average_actual_aqi": float(
            actual.mean()
        ),
        "average_predicted_aqi": float(
            predicted.mean()
        ),
    }


def calculate_rolling_accuracy(df, window=7):
    if not isinstance(window, int) or window < 2:
        raise ValueError(
            "Rolling window must be an integer of at least 2."
        )

    data = prepare_monitoring_data(df)

    if len(data) < window:
        raise ValueError(
            f"At least {window} records are required."
        )

    data["rolling_mae"] = (
        data["absolute_error"]
        .rolling(window=window)
        .mean()
    )

    data["rolling_rmse"] = np.sqrt(
        data["squared_error"]
        .rolling(window=window)
        .mean()
    )

    data["rolling_bias"] = (
        data["prediction_error"]
        .rolling(window=window)
        .mean()
    )

    return data


def detect_model_drift(
    df,
    window=7,
    degradation_threshold=1.5,
    minimum_baseline_mae=1.0,
):
    if not isinstance(window, int) or window < 2:
        raise ValueError(
            "Window must be an integer of at least 2."
        )

    if degradation_threshold <= 1:
        raise ValueError(
            "Degradation threshold must be greater than 1."
        )

    if minimum_baseline_mae <= 0:
        raise ValueError(
            "Minimum baseline MAE must be positive."
        )

    data = prepare_monitoring_data(df)

    if len(data) < window * 2:
        raise ValueError(
            f"At least {window * 2} records are required "
            "for drift detection."
        )

    baseline = data.iloc[:-window]
    recent = data.iloc[-window:]

    baseline_mae = float(
        baseline["absolute_error"].mean()
    )

    recent_mae = float(
        recent["absolute_error"].mean()
    )

    effective_baseline = max(
        baseline_mae,
        minimum_baseline_mae,
    )

    degradation_ratio = (
        recent_mae / effective_baseline
    )

    drift_detected = (
        recent_mae > effective_baseline * degradation_threshold
    )

    if drift_detected:
        status = "Drift Detected"
        recommendation = (
            "Model performance has deteriorated. "
            "Investigate data changes and evaluate model retraining."
        )
    else:
        status = "Stable"
        recommendation = (
            "No significant recent increase in prediction error detected."
        )

    return {
        "status": status,
        "drift_detected": bool(drift_detected),
        "baseline_mae": baseline_mae,
        "recent_mae": recent_mae,
        "degradation_ratio": float(degradation_ratio),
        "threshold": degradation_threshold,
        "window": window,
        "recommendation": recommendation,
    }


def generate_monitoring_report(df):
    data = prepare_monitoring_data(df)

    if len(data) < 14:
        raise ValueError(
            "At least 14 valid prediction records are required "
            "to generate a monitoring report."
        )

    metrics = calculate_monitoring_metrics(data)

    rolling = calculate_rolling_accuracy(
        data,
        window=7,
    )

    drift = detect_model_drift(
        data,
        window=7,
    )

    return {
        "metrics": metrics,
        "rolling_accuracy": rolling,
        "drift": drift,
        "monitoring_data": data,
    }


def evaluate_retraining_requirement(drift_report):
    required_fields = {
        "drift_detected",
        "recent_mae",
        "baseline_mae",
    }

    if not required_fields.issubset(drift_report):
        raise ValueError(
            "Invalid drift report."
        )

    if drift_report["drift_detected"]:
        return {
            "retraining_recommended": True,
            "reason": "Recent prediction error exceeds the configured drift threshold.",
        }

    return {
        "retraining_recommended": False,
        "reason": "Current prediction performance is within the configured threshold.",
    }
