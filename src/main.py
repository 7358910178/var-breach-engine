import pandas as pd

from baseline_builder import load_history
from var_change_engine import calculate_var_changes
from breach_detector import detect_breaches
from attribution_engine import calculate_attribution
from excel_exporter import export_excel


history = load_history()

day4 = history[
    history["Business_Date"] == "2027-01-04"
].copy()

day5 = history[
    history["Business_Date"] == "2027-01-05"
].copy()

day6 = pd.read_csv(
    "data/daily/Day6.csv"
)

result = calculate_var_changes(
    day4,
    day5,
    day6
)

result = detect_breaches(result)

result = calculate_attribution(result)

export_excel(result)

print("\nVaR Breach Engine Completed Successfully")

print(
    result[
        [
            "Desk_ID",
            "Desk_Delta_VaR",
            "Previous_Desk_Delta_VaR",
            "Desk_Gamma_VaR"
        ]
    ].drop_duplicates()
)
