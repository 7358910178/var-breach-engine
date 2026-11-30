import numpy as np


def detect_breaches(df):

    df["Breach_Flag"] = np.where(
        df["Desk_VaR"]
        >
        df["Desk_VaR_Limit"],
        "Y",
        "N"
    )

    df["Breach_Type"] = np.where(
        df["Breach_Flag"] == "Y",
        "VAR_LIMIT",
        ""
    )

    return df
