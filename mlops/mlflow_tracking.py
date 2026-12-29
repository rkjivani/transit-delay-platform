
import mlflow
import mlflow.sklearn
import pandas as pd
import joblib

mlflow.set_tracking_uri("sqlite:///mlflow.db")

from sklearn.metrics import accuracy_score

from mlops.experiment_config import (
    EXPERIMENT_NAME,
    TRACKING_URI,
)
from ml.preprocessing import prepare_training_data


def track_model():

    mlflow.set_tracking_uri("sqlite:///mlflow.db")
    mlflow.set_experiment(EXPERIMENT_NAME)

    df = pd.read_csv("data/eta_training_dataset.csv")

    X_train, X_test, y_train, y_test = (
        prepare_training_data(df)
    )

    model = joblib.load(
        "models/artifacts/lightgbm_model.joblib"
    )

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    with mlflow.start_run():

        mlflow.log_param("model", "LightGBM")
        mlflow.log_param("training_rows", len(X_train))
        mlflow.log_param("testing_rows", len(X_test))

        mlflow.log_metric("accuracy", accuracy)

        mlflow.sklearn.log_model(
    sk_model=model,
    name="mbta_eta_model",
    skops_trusted_types=[
        "collections.OrderedDict",
        "lightgbm.basic.Booster",
        "lightgbm.sklearn.LGBMClassifier"
    ]
)
 
    print("MLflow tracking completed.")
    print("Accuracy:", accuracy)


if __name__ == "__main__":
    track_model()