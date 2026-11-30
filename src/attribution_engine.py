import pandas as pd


def calculate_attribution(df):

    # --------------------------------
    # Initialize
    # --------------------------------

    df["Trade_Rank"] = None

    df["Top_Contributor_Flag"] = ""

    df["Breach_Attribution_Pct"] = None

    # --------------------------------
    # Process only breached desks
    # --------------------------------

    breached_desks = df[
        df["Breach_Flag"] == "Y"
    ]["Desk_ID"].unique()

    for desk in breached_desks:

        desk_df = df[
            df["Desk_ID"] == desk
        ]

        # --------------------------------
        # Rank trades
        # --------------------------------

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

        # --------------------------------
        # Default breached trades = N
        # --------------------------------

        df.loc[
            desk_df.index,
            "Top_Contributor_Flag"
        ] = "N"

        # --------------------------------
        # Identify top contributor
        # --------------------------------

        top_index = desk_df[
            "Trade_VaR_Contribution"
        ].idxmax()

        df.loc[
            top_index,
            "Top_Contributor_Flag"
        ] = "Y"

        # --------------------------------
        # Attribution %
        # --------------------------------

        total = desk_df[
            "Trade_VaR_Contribution"
        ].sum()

        if total > 0:

            df.loc[
                desk_df.index,
                "Breach_Attribution_Pct"
            ] = (
                desk_df[
                    "Trade_VaR_Contribution"
                ]
                / total
                * 100
            ).round(2)

    return df