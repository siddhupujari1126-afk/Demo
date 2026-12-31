
import pandas as pd

from config.settings import HISTORICAL_DATA_PATH
from core.data_validator import validate_columns


def load_historical_data():
    """Load and prepare AtmoSync's historical pollution dataset."""

    if not HISTORICAL_DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {HISTORICAL_DATA_PATH}"
        )

    df = pd.read_csv(HISTORICAL_DATA_PATH)

    validate_columns(df)

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    df = df.dropna(subset=["date"])

    df = df.sort_values("date").reset_index(drop=True)

    return df
