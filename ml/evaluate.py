
import pandas as pd
import joblib
import json
import os

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
)

from ml.preprocessing import prepare_training_data


def evaluate_model(model_path, model_name):

    df = pd.read_csv("data/eta_training_dataset.csv")

    X_train, X_test, y_train, y_test = (
        prepare_training_data(df)
    )

    model = joblib.load(model_path)

    predictions = model.predict(X_test)

    results = {
        "model": model_name,
        "accuracy": float(
            accuracy_score(y_test, predictions)
        ),
        "precision": float(
            precision_score(
                y_test, predictions, zero_division=0
            )
        ),
        "recall": float(
            recall_score(
                y_test, predictions, zero_division=0
            )
        ),
        "f1_score": float(
            f1_score(
                y_test, predictions, zero_division=0
            )
        ),
        "confusion_matrix": confusion_matrix(
            y_test, predictions
        ).tolist()
    }

    return results


def main():

    results = [
        evaluate_model(
            "models/artifacts/baseline_model.joblib",
            "Logistic Regression"
        ),
        evaluate_model(
            "models/artifacts/lightgbm_model.joblib",
            "LightGBM"
        )
    ]

    os.makedirs("reports", exist_ok=True)

    with open("reports/model_evaluation.json", "w") as file:
        json.dump(results, file, indent=4)

    print(json.dumps(results, indent=4))


if __name__ == "__main__":
    main()