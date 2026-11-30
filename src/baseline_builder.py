# import pandas as pd

# def load_history():

#     path = "data/historical/Historical_Baseline_Days1_5_V2.csv"

#     df = pd.read_csv(path)

#     print(df.head())

#     return df

#! process 2

import pandas as pd


def load_history():

    path = "data/historical/Historical_Baseline_Days1_5_V2.csv"

    df = pd.read_csv(path)

    return df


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