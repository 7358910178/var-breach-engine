import pandas as pd
import numpy as np

# Load historical file
df = pd.read_csv(
    "data/historical/Historical_Baseline_Days1_5_V2.csv"
)

# Take only Day5
day5 = df[
    df["Business_Date"] == "2027-01-05"
].copy()

# Change date
day5["Business_Date"] = "2027-01-06"

# ----------------------------------
# DESK VAR LIMITS
# ----------------------------------

desk_limits = {
    "D01": 9000000,
    "D02": 10000000,
    "D03": 11000000,
    "D04": 12000000,
    "D05": 13000000,
    "D06": 9000000,
    "D07": 9000000,
    "D08": 11000000,
    "D09": 12000000,
    "D10": 13000000
}

# ----------------------------------
# BREACH DESKS
# ----------------------------------

breach_desks = ["D04", "D05", "D10"]

# ----------------------------------
# CREATE NEW VAR
# ----------------------------------

new_var = {}

for desk in day5["Desk_ID"].unique():

    current_var = day5.loc[
        day5["Desk_ID"] == desk,
        "Desk_VaR"
    ].iloc[0]

    if desk in breach_desks:

        new_var[desk] = current_var * 1.18

    else:

        new_var[desk] = current_var * np.random.uniform(
            0.98,
            1.03
        )

# ----------------------------------
# UPDATE VAR
# ----------------------------------

day5["Desk_VaR"] = day5["Desk_ID"].map(new_var)

# ----------------------------------
# UPDATE CAPITAL
# ----------------------------------

capital_multipliers = {
    "D01": 2.8,
    "D02": 2.7,
    "D03": 3.0,
    "D04": 3.3,
    "D05": 3.5,
    "D06": 2.8,
    "D07": 3.0,
    "D08": 3.2,
    "D09": 3.4,
    "D10": 3.6
}

day5["Desk_Capital"] = (
    day5["Desk_ID"].map(capital_multipliers)
    * day5["Desk_VaR"]
)

# ----------------------------------
# UPDATE TRADE CONTRIBUTIONS
# ----------------------------------

day5["Trade_VaR_Contribution"] = (
    day5["Trade_VaR_Contribution"]
    * np.random.uniform(
        0.90,
        1.15,
        len(day5)
    )
).round(0)

# ----------------------------------
# ADD LIMIT COLUMN
# ----------------------------------

day5["Desk_VaR_Limit"] = (
    day5["Desk_ID"].map(
        desk_limits
    )
)

# ----------------------------------
# SAVE
# ----------------------------------

output_path = "data/daily/Day6.csv"

day5.to_csv(
    output_path,
    index=False
)

print(
    f"Day6 generated successfully -> {output_path}"
)
