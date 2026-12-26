
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


FEATURE_COLUMNS = [
    "direction_id",
    "stop_sequence",
]

TARGET_COLUMN = "eta_within_5_min"


def prepare_training_data(df):

    data = df.copy()

    for column in FEATURE_COLUMNS:
        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

    data[FEATURE_COLUMNS] = data[FEATURE_COLUMNS].fillna(0)

    X = data[FEATURE_COLUMNS]
    y = data[TARGET_COLUMN]

    if y.nunique() < 2:
        raise ValueError(
            "Training data needs both ETA classes (within 5 minutes and beyond 5 minutes). Collect more data."
        )

    return train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )