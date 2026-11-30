import pandas as pd


def calculate_var_changes(day4_df, day5_df, day6_df):

    # =====================
    # Trade Level
    # =====================

    merged = day6_df.merge(
        day5_df[
            [
                "Trade_ID",
                "Trade_VaR_Contribution"
            ]
        ],
        on="Trade_ID",
        how="left",
        suffixes=("", "_Previous")
    )

    merged["Previous_Trade_VaR_Contribution"] = (
        merged["Trade_VaR_Contribution_Previous"]
    )

    merged["Trade_Delta_VaR"] = (
        merged["Trade_VaR_Contribution"]
        -
        merged["Previous_Trade_VaR_Contribution"]
    )

    # =====================
    # Day 4 Data
    # =====================

    day4_desk = (
        day4_df
        .groupby("Desk_ID")
        .agg(
            Day4_VaR=("Desk_VaR", "first")
        )
        .reset_index()
    )

    # =====================
    # Day 5 Data
    # =====================

    day5_desk = (
        day5_df
        .groupby("Desk_ID")
        .agg(
            Previous_Desk_VaR=("Desk_VaR", "first"),
            Previous_Capital=("Desk_Capital", "first")
        )
        .reset_index()
    )

    merged = merged.merge(
        day5_desk,
        on="Desk_ID",
        how="left"
    )

    merged = merged.merge(
        day4_desk,
        on="Desk_ID",
        how="left"
    )

    # =====================
    # Desk Delta
    # =====================

    merged["Desk_Delta_VaR"] = (
        merged["Desk_VaR"]
        -
        merged["Previous_Desk_VaR"]
    )

    # =====================
    # Previous Delta
    # =====================

    merged["Previous_Desk_Delta_VaR"] = (
        merged["Previous_Desk_VaR"]
        -
        merged["Day4_VaR"]
    )

    # =====================
    # Desk Gamma
    # =====================

    merged["Desk_Gamma_VaR"] = (
        merged["Desk_Delta_VaR"]
        -
        merged["Previous_Desk_Delta_VaR"]
    )

    # =====================
    # Capital
    # =====================

    merged["Capital_Change"] = (
        merged["Desk_Capital"]
        -
        merged["Previous_Capital"]
    )

    return merged