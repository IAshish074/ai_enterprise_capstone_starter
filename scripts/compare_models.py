import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import mean_absolute_error
from app.config import DATA_PATH, ARTIFACT_DIR
from app.model import train_models

def main():
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH, parse_dates=["date"])
    results = train_models(df)

    labels = ["Baseline\nLinear Regression", "Candidate\nRandom Forest"]
    values = [results["baseline_mae"], results["candidate_mae"]]

    plt.figure(figsize=(8, 5))
    plt.bar(labels, values)
    plt.ylabel("Mean Absolute Error")
    plt.title("Candidate Model vs Baseline")
    plt.tight_layout()
    plt.savefig(ARTIFACT_DIR / "model_vs_baseline.png")
    plt.close()

    print("Baseline MAE:", results["baseline_mae"])
    print("Candidate MAE:", results["candidate_mae"])

if __name__ == "__main__":
    main()
