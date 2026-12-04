import pandas as pd


def generate_breach_summary(df):

    summaries = []

    breached_desks = (
        df[
            df["Breach_Flag"] == "Y"
        ]["Desk_ID"]
        .unique()
    )

    for desk in breached_desks:

        desk_df = df[
            df["Desk_ID"] == desk
        ].copy()

        desk_var = float(
            desk_df["Desk_VaR"].iloc[0]
        )

        desk_limit = float(
            desk_df["Desk_VaR_Limit"].iloc[0]
        )

        delta_var = float(
            desk_df["Desk_Delta_VaR"].iloc[0]
        )

        gamma_var = float(
            desk_df["Desk_Gamma_VaR"].iloc[0]
        )

        capital_change = float(
            desk_df["Capital_Change"].iloc[0]
        )

        breach_amount = (
            desk_var - desk_limit
        )

        top_trades = (
            desk_df
            .sort_values(
                by="Breach_Attribution_Pct",
                ascending=False
            )
            .head(3)
        )

        trade_text = []

        for _, row in top_trades.iterrows():

            trade_text.append(
                f"{row['Trade_ID']} "
                f"({row['Breach_Attribution_Pct']}%)"
            )

        summary = (
            f"Desk {desk} breached its VaR limit by "
            f"{breach_amount:,.0f}. "
            f"Current VaR was {desk_var:,.0f} "
            f"against a limit of {desk_limit:,.0f}. "
            f"Desk Delta VaR was {delta_var:,.0f} "
            f"and Desk Gamma VaR was {gamma_var:,.0f}. "
            f"Capital changed by {capital_change:,.0f}. "
            f"Top contributing trades were "
            f"{', '.join(trade_text)}."
        )

        summaries.append(summary)

    return summaries


def generate_management_summary(df):

    breached_desks = (
        df[
            df["Breach_Flag"] == "Y"
        ]["Desk_ID"]
        .nunique()
    )

    total_desks = (
        df["Desk_ID"]
        .nunique()
    )

    if breached_desks == 0:

        return (
            f"No VaR limit breaches were "
            f"identified across "
            f"{total_desks} desks."
        )

    return (
        f"{breached_desks} out of "
        f"{total_desks} desks breached "
        f"their VaR limits. "
        f"Refer to the Breach_Summary "
        f"worksheet for details."
    )
