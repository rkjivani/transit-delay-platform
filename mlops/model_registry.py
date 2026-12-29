
import mlflow
from mlflow.tracking import MlflowClient

mlflow.set_tracking_uri("sqlite:///mlflow.db")

EXPERIMENT_NAME = "MBTA_ETA_Prediction"
MODEL_NAME = "MBTA_ETA_Classifier"
MODEL_ARTIFACT_NAME = "mbta_eta_model"


def register_latest_model():
    client = MlflowClient()

    experiment = client.get_experiment_by_name(EXPERIMENT_NAME)

    if experiment is None:
        raise ValueError(
            f"Experiment '{EXPERIMENT_NAME}' not found."
        )

    runs = client.search_runs(
        experiment_ids=[experiment.experiment_id],
        order_by=["attributes.start_time DESC"],
        max_results=10
    )

    if not runs:
        raise ValueError("No MLflow runs found.")

    model_uri = None

    for run in runs:
        candidate_uri = (
            f"runs:/{run.info.run_id}/{MODEL_ARTIFACT_NAME}"
        )

        try:
            mlflow.sklearn.load_model(candidate_uri)
            model_uri = candidate_uri
            break
        except Exception:
            continue

    if model_uri is None:
        raise ValueError(
            "No successfully logged model found. "
            "Run mlops.mlflow_tracking again first."
        )

    result = mlflow.register_model(
        model_uri=model_uri,
        name=MODEL_NAME
    )

    print("Successfully registered model.")
    print("Model name:", result.name)
    print("Model version:", result.version)


if __name__ == "__main__":
    register_latest_model()