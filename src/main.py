import shutil
import pandas as pd

from baseline_builder import load_history
from var_change_engine import calculate_var_changes
from breach_detector import detect_breaches
from attribution_engine import calculate_attribution
from excel_exporter import export_excel
from pathlib import Path

history = load_history()
daily_folder = Path("data/daily")

latest_file = sorted(
    daily_folder.glob("*.csv")
)[-1]

current_day = pd.read_csv(
    latest_file
)

result = calculate_var_changes(
    history,
    current_day
)

result = detect_breaches(result)

result = calculate_attribution(result)

export_excel(result)

archive_destination = (
    f"data/archive/{latest_file.name}"
)

historical_destination = (
    f"data/historical/{latest_file.name}"
)

# Copy into historical

shutil.copy(
    latest_file,
    historical_destination
)

# Move processed file out of daily

shutil.move(
    latest_file,
    archive_destination
)

print(
    f"Archived file: {latest_file.name}"
)

print("\nVaR Breach Engine Completed Successfully")


