
import pandas as pd

from anomaly_detection.rolling_statistics import (
    calculate_rolling_statistics
)


def detect_anomalies(df, threshold=3.0):

    result = calculate_rolling_statistics(df)

    result["z_score"] = (
        (result["eta_minutes"] - result["rolling_mean"])
        / result["rolling_std"].replace(0, pd.NA)
    )

    result["is_anomaly"] = (
        result["z_score"].abs() > threshold
    ).fillna(False)

    return result