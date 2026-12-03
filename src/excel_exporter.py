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
            f"{Path(report_name).stem}"
            "_Enriched.xlsx"
        )

    elif "Business_Date" in df.columns:

        business_date = pd.to_datetime(
            df["Business_Date"]
        ).iloc[0].strftime("%Y%m%d")

        output_name = (
            f"{business_date}"
            "_Enriched.xlsx"
        )

    else:

        output_name = (
            "VaR_Enriched.xlsx"
        )

    output_file = (
        output_folder
        / output_name
    )

    # --------------------------------
    # Create summary dataframes
    # --------------------------------

    summary_rows = []

    for item in generate_breach_summary(df):

        summary_rows.append(
            {
                "Summary": item
            }
        )

    summary_df = pd.DataFrame(
        summary_rows
    )

    executive_df = pd.DataFrame(
        {
            "Management Summary":
            [
                generate_management_summary(df)
            ]
        }
    )

    # --------------------------------
    # Breach Desk Summary Sheet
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

    # --------------------------------
    # Top Trade Per Breached Desk
    # --------------------------------

    top_trades = (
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
            top_trades,
            on="Desk_ID",
            how="left"
        )
    )

    # --------------------------------
    # Write Excel
    # --------------------------------

    with pd.ExcelWriter(
        output_file,
        engine="xlsxwriter"
    ) as writer:

        # Main Results

        df.to_excel(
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

        # Breach Narrative

        summary_df.to_excel(
            writer,
            sheet_name="Breach_Summary",
            index=False
        )

        # Management Summary

        breach_summary_df.to_excel(
            writer,
            sheet_name="Desk_Summary",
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
        f"Excel exported: "
        f"{output_file}"
    )
    