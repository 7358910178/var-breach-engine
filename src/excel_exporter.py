import pandas as pd
from pathlib import Path

from breach_summary import (
    generate_breach_summary,
    generate_management_summary
)


def export_excel(df, report_name=None):

    output_folder = Path("data/output")

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    # --------------------------------
    # Output file name
    # --------------------------------

    if report_name:

        output_name = (
            f"{Path(report_name).stem}_Enriched.xlsx"
        )

    elif "Business_Date" in df.columns:

        business_date = pd.to_datetime(
            df["Business_Date"]
        ).iloc[0].strftime("%Y%m%d")

        output_name = (
            f"{business_date}_Enriched.xlsx"
        )

    else:

        output_name = "VaR_Enriched.xlsx"

    output_file = output_folder / output_name

    # --------------------------------
    # Executive Summary
    # --------------------------------

    executive_df = pd.DataFrame(
        {
            "Management Summary":
            [
                generate_management_summary(df)
            ]
        }
    )

    # --------------------------------
    # Breach Narrative Summary
    # --------------------------------

    summary_df = pd.DataFrame(
        {
            "Summary":
            generate_breach_summary(df)
        }
    )

    # --------------------------------
    # Desk Summary Sheet
    # --------------------------------

    breach_summary_df = (
        df[
            df["Breach_Flag"] == "Y"
        ]
        .groupby("Desk_ID")
        .agg(
            Desk_VaR=(
                "Desk_VaR",
                "first"
            ),
            Desk_VaR_Limit=(
                "Desk_VaR_Limit",
                "first"
            ),
            Desk_Delta_VaR=(
                "Desk_Delta_VaR",
                "first"
            ),
            Desk_Gamma_VaR=(
                "Desk_Gamma_VaR",
                "first"
            ),
            Capital_Change=(
                "Capital_Change",
                "first"
            )
        )
        .reset_index()
    )

    top_trade_df = (
        df[
            df[
                "Top_Contributor_Flag"
            ] == "Y"
        ][
            [
                "Desk_ID",
                "Trade_ID",
                "Breach_Attribution_Pct"
            ]
        ]
    )

    breach_summary_df = (
        breach_summary_df.merge(
            top_trade_df,
            on="Desk_ID",
            how="left"
        )
    )

    # --------------------------------
    # Top 10 Trades Sheet
    # --------------------------------

    top10_rows = []

    breached_desks = (
        df[
            df["Breach_Flag"] == "Y"
        ]["Desk_ID"].unique()
    )

    for desk in breached_desks:

        desk_top10 = (
            df[
                (df["Desk_ID"] == desk)
                &
                (df["Breach_Flag"] == "Y")
            ]
            .sort_values(
                by="Breach_Attribution_Pct",
                ascending=False
            )
            .head(10)
        )

        top10_rows.append(
            desk_top10
        )

    if top10_rows:

        top10_df = pd.concat(
            top10_rows,
            ignore_index=True
        )

    else:

        top10_df = pd.DataFrame()

    # --------------------------------
    # Results Sheet Ordering
    # --------------------------------

    breached_df = (
        df[
            df["Breach_Flag"] == "Y"
        ]
        .sort_values(
            by=[
                "Desk_ID",
                "Breach_Attribution_Pct"
            ],
            ascending=[
                True,
                False
            ]
        )
    )

    non_breached_df = (
        df[
            df["Breach_Flag"] != "Y"
        ]
    )

    results_df = pd.concat(
        [
            breached_df,
            non_breached_df
        ],
        ignore_index=True
    )

    # --------------------------------
    # Write Workbook
    # --------------------------------

    with pd.ExcelWriter(
        output_file,
        engine="xlsxwriter"
    ) as writer:

        # Results

        results_df.to_excel(
            writer,
            sheet_name="Results",
            index=False
        )

        # Executive Summary

        executive_df.to_excel(
            writer,
            sheet_name="Executive_Summary",
            index=False
        )

        # Breach Summary

        summary_df.to_excel(
            writer,
            sheet_name="Breach_Summary",
            index=False
        )

        # Desk Summary

        breach_summary_df.to_excel(
            writer,
            sheet_name="Desk_Summary",
            index=False
        )

        # Top 10 Trades

        if not top10_df.empty:

            top10_df[
                [
                    "Desk_ID",
                    "Trade_ID",
                    "Trade_Rank",
                    "Trade_VaR_Contribution",
                    "Trade_Delta_VaR",
                    "Breach_Attribution_Pct",
                    "Top_Contributor_Flag"
                ]
            ].to_excel(
                writer,
                sheet_name="Top10_Trades",
                index=False
            )

        workbook = writer.book

        header_format = workbook.add_format(
            {
                "bold": True,
                "bg_color": "#D9EAD3"
            }
        )

        for sheet in writer.sheets.values():

            sheet.set_row(
                0,
                None,
                header_format
            )

    print(
        f"Excel exported: {output_file}"
    )
