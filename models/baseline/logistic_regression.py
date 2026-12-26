
import joblib
import os
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

from ml.preprocessing import prepare_training_data


def train_baseline():

    df = pd.read_csv("data/eta_training_dataset.csv")

    X_train, X_test, y_train, y_test = (
        prepare_training_data(df)
    )

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=42
        ))
    ])

    model.fit(X_train, y_train)

    os.makedirs("models/artifacts", exist_ok=True)

    joblib.dump(
        model,
        "models/artifacts/baseline_model.joblib"
    )

    print("Baseline model trained.")
    print("Training rows:", len(X_train))
    print("Testing rows:", len(X_test))


if __name__ == "__main__":
    train_baseline()