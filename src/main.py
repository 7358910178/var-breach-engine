import pandas as pd

from baseline_builder import load_history
from var_change_engine import calculate_var_changes
from breach_detector import detect_breaches
from attribution_engine import calculate_attribution
from excel_exporter import export_excel


history = load_history()



day6 = pd.read_csv(
    "data/daily/Day6.csv"
)

result = calculate_var_changes(
    history,
    day6
)

result = detect_breaches(result)

result = calculate_attribution(result)

export_excel(result)

print("\nVaR Breach Engine Completed Successfully")


