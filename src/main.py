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

daily_files = sorted(daily_folder.glob("*.csv"))

if not daily_files:
    raise FileNotFoundError(
        "No daily CSV files found in data/daily"
    )

dated_files = []
for daily_file in daily_files:
    daily_df = pd.read_csv(daily_file)
    business_dates = pd.to_datetime(
        daily_df["Business_Date"],
        errors="coerce"
    )
    dated_files.append(
        (business_dates.max(), daily_file)
    )

latest_file = max(
    dated_files,
    key=lambda item: item[0]
)[1]

current_day = pd.read_csv(
    latest_file
)

result = calculate_var_changes(
    history,
    current_day
)

result = detect_breaches(result)

result = calculate_attribution(result)

export_excel(result, latest_file.name)

archive_destination = (
    f"data/archive/{latest_file.name}"
)

historical_destination = (
    f"data/historical/{latest_file.name}"
)

# Copy into historical

Path("data/archive").mkdir(parents=True, exist_ok=True)
Path("data/historical").mkdir(parents=True, exist_ok=True)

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


