
import joblib
import os
import pandas as pd

from lightgbm import LGBMClassifier
from ml.preprocessing import prepare_training_data


def train_lightgbm():

    df = pd.read_csv("data/eta_training_dataset.csv")

    X_train, X_test, y_train, y_test = (
        prepare_training_data(df)
    )

    model = LGBMClassifier(
        n_estimators=100,
        learning_rate=0.05,
        max_depth=5,
        random_state=42,
        verbosity=-1
    )

    model.fit(X_train, y_train)

    os.makedirs("models/artifacts", exist_ok=True)

    joblib.dump(
        model,
        "models/artifacts/lightgbm_model.joblib"
    )

    print("LightGBM model trained.")
    print("Training rows:", len(X_train))
    print("Testing rows:", len(X_test))


if __name__ == "__main__":
    train_lightgbm()