
import os
import pandas as pd

from anomaly_detection.zscore_detector import detect_anomalies


def generate_anomaly_report(
    input_path="data/eta_training_dataset.csv"
):

    df = pd.read_csv(input_path)

    if "eta_minutes" not in df.columns:
        raise ValueError("eta_minutes column is missing")

    result = detect_anomalies(df)

    os.makedirs("reports", exist_ok=True)

    result.to_csv(
        "reports/anomaly_report.csv",
        index=False
    )

    print("Total records:", len(result))
    print(
        "Detected anomalies:",
        int(result["is_anomaly"].sum())
    )

    return result


if __name__ == "__main__":
    generate_anomaly_report()