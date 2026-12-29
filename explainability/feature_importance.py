
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from mlops.experiment_config import FEATURE_COLUMNS


def create_feature_importance():

    model = joblib.load(
        "models/artifacts/lightgbm_model.joblib"
    )

    importance = model.feature_importances_

    result = pd.DataFrame({
        "feature": FEATURE_COLUMNS,
        "importance": importance
    }).sort_values(
        "importance",
        ascending=False
    )

    print(result)

    result.to_csv(
        "reports/feature_importance.csv",
        index=False
    )

    result.plot(
        x="feature",
        y="importance",
        kind="bar",
        legend=False,
        title="LightGBM Feature Importance"
    )

    plt.tight_layout()
    plt.savefig("reports/feature_importance.png")
    plt.close()


if __name__ == "__main__":
    create_feature_importance()