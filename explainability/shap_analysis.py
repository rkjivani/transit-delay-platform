
import joblib
import pandas as pd
import shap

from ml.preprocessing import prepare_training_data


def run_shap_analysis():

    df = pd.read_csv("data/eta_training_dataset.csv")

    X_train, X_test, y_train, y_test = (
        prepare_training_data(df)
    )

    model = joblib.load(
        "models/artifacts/lightgbm_model.joblib"
    )

    explainer = shap.TreeExplainer(model)

    shap_values = explainer.shap_values(X_test)

    shap.summary_plot(
        shap_values,
        X_test,
        show=False
    )

    import matplotlib.pyplot as plt

    plt.tight_layout()
    plt.savefig("reports/shap_summary.png")
    plt.close()

    print("SHAP analysis saved.")


if __name__ == "__main__":
    run_shap_analysis()