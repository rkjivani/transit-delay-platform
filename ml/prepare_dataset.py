
import pandas as pd

from ingestion.mbta_client import MBTAClient


def prepare_dataset():
    client = MBTAClient()

    response = client.get_predictions()
    records = response.get("data", [])

    rows = []

    for record in records:
        attributes = record.get("attributes", {}) or {}

        arrival_time = attributes.get("arrival_time")
        departure_time = attributes.get("departure_time")

        if not arrival_time:
            continue

        rows.append({
            "event_id": record.get("id"),
            "event_type": record.get("type"),
            "arrival_time": arrival_time,
            "departure_time": departure_time,
            "direction_id": attributes.get("direction_id"),
            "stop_sequence": attributes.get("stop_sequence"),
            "status": attributes.get("status"),
        })

    df = pd.DataFrame(rows)

    if df.empty:
        raise ValueError(
            "No prediction records with arrival times were returned."
        )

    df["arrival_time"] = pd.to_datetime(
        df["arrival_time"], utc=True, errors="coerce"
    )

    # Capture time is the time this dataset is collected.
    df["collected_at"] = pd.Timestamp.now(tz="UTC")

    df["eta_minutes"] = (
        df["arrival_time"] - df["collected_at"]
    ).dt.total_seconds() / 60

    df = df.dropna(subset=["eta_minutes"])

    # Remove predictions that are already in the past.
    df = df[df["eta_minutes"] >= 0]

    df["eta_within_5_min"] = (
        df["eta_minutes"] <= 5
    ).astype(int)

    return df


if __name__ == "__main__":
    dataset = prepare_dataset()

    import os
    os.makedirs("data", exist_ok=True)

    dataset.to_csv(
        "data/eta_training_dataset.csv",
        index=False
    )

    print("Dataset created:", dataset.shape)
    print(dataset.head())
