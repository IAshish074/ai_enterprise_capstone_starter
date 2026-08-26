from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

FEATURES = ["year", "month", "month_index", "country_code"]

COUNTRIES = {
    "India": 0,
    "United States": 1,
    "United Kingdom": 2,
    "Canada": 3,
    "Australia": 4,
    "Germany": 5,
}

def make_features(df):
    out = df.copy()
    dates = pd.to_datetime(out["date"])
    out["year"] = dates.dt.year
    out["month"] = dates.dt.month
    out["month_index"] = (
        (dates.dt.year - dates.dt.year.min()) * 12 + dates.dt.month
    )
    out["country_code"] = out["country"].map(COUNTRIES)
    if out["country_code"].isna().any():
        raise ValueError("Unknown country")
    return out[FEATURES]

def train_models(df):
    data = df.sort_values("date").copy()
    X = make_features(data)
    y = data["revenue"].astype(float)

    split = max(1, int(len(data) * 0.8))
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]

    baseline = LinearRegression()
    candidate = RandomForestRegressor(
        n_estimators=120, random_state=42, min_samples_leaf=2
    )

    baseline.fit(X_train, y_train)
    candidate.fit(X_train, y_train)

    baseline_mae = mean_absolute_error(y_test, baseline.predict(X_test))
    candidate_mae = mean_absolute_error(y_test, candidate.predict(X_test))

    return {
        "baseline": baseline,
        "candidate": candidate,
        "baseline_mae": float(baseline_mae),
        "candidate_mae": float(candidate_mae),
    }

def save_models(results, model_path, baseline_path):
    Path(model_path).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(results["candidate"], model_path)
    joblib.dump(results["baseline"], baseline_path)

def load_model(model_path):
    return joblib.load(model_path)

def predict(model, date, duration, country=None):
    dates = pd.date_range(pd.Timestamp(date), periods=int(duration), freq="MS")
    selected = list(COUNTRIES) if country is None else [country]
    unknown = [c for c in selected if c not in COUNTRIES]
    if unknown:
        raise ValueError(f"Unknown country: {unknown[0]}")

    rows = []
    for c in selected:
        for d in dates:
            rows.append({"date": d, "country": c})

    frame = pd.DataFrame(rows)
    features = make_features(frame)
    values = model.predict(features)

    result = frame.copy()
    result["prediction"] = np.round(values, 2)
    return result
