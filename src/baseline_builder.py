import pandas as pd
from pathlib import Path


def load_history():
    historical_folder = Path("data/historical")
    files = sorted(historical_folder.glob("*.csv"))

    if not files:
        raise FileNotFoundError(
            "No historical CSV files found in data/historical"
        )

    all_data = [
        pd.read_csv(file)
        for file in files
    ]

    history = pd.concat(
        all_data,
        ignore_index=True
    )

    return history


def calculate_baseline_metrics(df):

    baseline = (
        df.groupby("Desk_ID")
        .agg(
            Average_VaR=("Desk_VaR", "mean"),
            Average_Capital=("Desk_Capital", "mean")
        )
        .reset_index()
    )

    return baseline