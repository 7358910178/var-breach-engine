import pandas as pd


def export_excel(df):

    output_file = (
        "data/output/Day6_Enriched.xlsx"
    )

    with pd.ExcelWriter(
        output_file,
        engine="xlsxwriter"
    ) as writer:

        df.to_excel(
            writer,
            sheet_name="Results",
            index=False
        )

    print(
        f"Excel exported: {output_file}"
    )
    