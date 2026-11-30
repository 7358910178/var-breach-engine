import pandas as pd


def calculate_var_changes(
    history_df,
    current_day_df
):

    # -----------------------------
    # Identify dates
    # -----------------------------

    history_df["Business_Date"] = pd.to_datetime(
        history_df["Business_Date"]
    )

    previous_dates = sorted(
        history_df["Business_Date"].unique()
    )
    if len(previous_dates) < 2:
        raise ValueError(
        "At least two historical days are required "
        "to calculate Gamma."
    )

    previous_day = previous_dates[-1]

    previous_previous_day = previous_dates[-2]

    # -----------------------------
    # Extract datasets
    # -----------------------------

    day_minus_1 = history_df[
        history_df["Business_Date"]
        ==
        previous_day
    ].copy()

    day_minus_2 = history_df[
        history_df["Business_Date"]
        ==
        previous_previous_day
    ].copy()

    # -----------------------------
    # Trade Level Merge
    # -----------------------------

    merged = current_day_df.merge(
        day_minus_1[
            [
                "Trade_ID",
                "Trade_VaR_Contribution"
            ]
        ],
        on="Trade_ID",
        how="left",
        suffixes=("", "_Previous")
    )

    merged[
        "Previous_Trade_VaR_Contribution"
    ] = (
        merged[
            "Trade_VaR_Contribution_Previous"
        ]
    )
    merged.drop(
    columns=[
        "Trade_VaR_Contribution_Previous"
    ],
    inplace=True
)

    merged["Trade_Delta_VaR"] = (
        merged["Trade_VaR_Contribution"]
        -
        merged[
            "Previous_Trade_VaR_Contribution"
        ]
    )

    # -----------------------------
    # Day Minus 1 Metrics
    # -----------------------------

    day_minus_1_metrics = (
        day_minus_1
        .groupby("Desk_ID")
        .agg(
            Previous_Desk_VaR=(
                "Desk_VaR",
                "first"
            ),
            Previous_Capital=(
                "Desk_Capital",
                "first"
            )
        )
        .reset_index()
    )

    # -----------------------------
    # Day Minus 2 Metrics
    # -----------------------------

    day_minus_2_metrics = (
        day_minus_2
        .groupby("Desk_ID")
        .agg(
            DayMinus2_VaR=(
                "Desk_VaR",
                "first"
            )
        )
        .reset_index()
    )

    merged = merged.merge(
        day_minus_1_metrics,
        on="Desk_ID",
        how="left"
    )

    merged = merged.merge(
        day_minus_2_metrics,
        on="Desk_ID",
        how="left"
    )

    # -----------------------------
    # Desk Delta
    # -----------------------------

    merged["Desk_Delta_VaR"] = (
        merged["Desk_VaR"]
        -
        merged["Previous_Desk_VaR"]
    )

    # -----------------------------
    # Previous Delta
    # -----------------------------

    merged[
        "Previous_Desk_Delta_VaR"
    ] = (
        merged["Previous_Desk_VaR"]
        -
        merged["DayMinus2_VaR"]
    )

    # -----------------------------
    # Desk Gamma
    # -----------------------------

    merged["Desk_Gamma_VaR"] = (
        merged["Desk_Delta_VaR"]
        -
        merged[
            "Previous_Desk_Delta_VaR"
        ]
    )

    # -----------------------------
    # Capital Change
    # -----------------------------

    merged["Capital_Change"] = (
        merged["Desk_Capital"]
        -
        merged["Previous_Capital"]
    )

    merged.drop(
        columns=[
            "DayMinus2_VaR"
        ],
        inplace=True
    )
    return merged