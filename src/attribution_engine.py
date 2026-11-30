import pandas as pd


def calculate_attribution(df):

# -------------------------
# Initialize
# -------------------------

    df["Trade_Rank"] = 0

    df["Top_Contributor_Flag"] = "N"

    df["Breach_Attribution_Pct"] = 0.0

    # -------------------------
    # Process only breached desks
    # -------------------------

    breached_desks = df[
        df["Breach_Flag"] == "Y"
    ]["Desk_ID"].unique()

    for desk in breached_desks:

        desk_df = df[
            df["Desk_ID"] == desk
        ]

        # Rank trades
        ranks = (
            desk_df[
                "Trade_VaR_Contribution"
            ]
            .rank(
                ascending=False,
                method="dense"
            )
        )

        df.loc[
            desk_df.index,
            "Trade_Rank"
        ] = ranks

        # Top contributor
        top_index = desk_df[
            "Trade_VaR_Contribution"
        ].idxmax()

        df.loc[
            top_index,
            "Top_Contributor_Flag"
        ] = "Y"

        # Attribution %
        total = desk_df[
            "Trade_VaR_Contribution"
        ].sum()

        df.loc[
            desk_df.index,
            "Breach_Attribution_Pct"
        ] = (
            desk_df[
                "Trade_VaR_Contribution"
            ]
            /
            total
            *
            100
        ).round(2)

    return df
