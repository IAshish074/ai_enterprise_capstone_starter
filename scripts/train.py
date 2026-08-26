import json
import pandas as pd
from app.config import DATA_PATH, MODEL_PATH, BASELINE_PATH, ARTIFACT_DIR
from app.model import train_models, save_models

def main():
    df = pd.read_csv(DATA_PATH, parse_dates=["date"])
    results = train_models(df)
    save_models(results, MODEL_PATH, BASELINE_PATH)

    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    metrics = {
        "baseline_mae": results["baseline_mae"],
        "candidate_mae": results["candidate_mae"],
        "selected_model": "RandomForestRegressor"
        if results["candidate_mae"] <= results["baseline_mae"]
        else "LinearRegression",
    }
    (ARTIFACT_DIR / "model_metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
