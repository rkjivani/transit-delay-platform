
EXPERIMENT_NAME = "MBTA_ETA_Prediction"

TRACKING_URI = "file:./mlruns"

MODEL_NAME = "MBTA_ETA_Classifier"

RANDOM_STATE = 42

TARGET_COLUMN = "eta_within_5_min"

FEATURE_COLUMNS = [
    "direction_id",
    "stop_sequence",
]