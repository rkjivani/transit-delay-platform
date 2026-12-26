
from models.baseline.logistic_regression import train_baseline
from models.advanced.lightgbm_model import train_lightgbm


def main():

    print("Training baseline model...")
    train_baseline()

    print("Training LightGBM model...")
    train_lightgbm()

    print("Model training completed.")


if __name__ == "__main__":
    main()