
import joblib
import pandas as pd


MODEL_PATH = "models/artifacts/lightgbm_model.joblib"


def predict_eta_class(direction_id, stop_sequence):

    model = joblib.load(MODEL_PATH)

    sample = pd.DataFrame([{
        "direction_id": direction_id,
        "stop_sequence": stop_sequence
    }])

    prediction = int(model.predict(sample)[0])

    probability = model.predict_proba(sample)[0].tolist()

    return {
        "eta_within_5_minutes": prediction,
        "class_probabilities": probability
    }


if __name__ == "__main__":
    print(predict_eta_class(0, 10))