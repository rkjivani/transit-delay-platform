
import pandas as pd


def calculate_rolling_statistics(
    df,
    value_column="eta_minutes",
    window=10
):
    result = df.copy()

    result["rolling_mean"] = (
        result[value_column]
        .rolling(window=window, min_periods=2)
        .mean()
    )

    result["rolling_std"] = (
        result[value_column]
        .rolling(window=window, min_periods=2)
        .std()
    )

    return result