from pathlib import Path
import numpy as np
import pandas as pd
from app.config import DATA_PATH
from app.model import COUNTRIES

def ingest_data(output_path=DATA_PATH):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    dates = pd.date_range("2021-01-01", "2025-12-01", freq="MS")
    rows = []
    base = {
        "India": 120000,
        "United States": 210000,
        "United Kingdom": 105000,
        "Canada": 95000,
        "Australia": 88000,
        "Germany": 115000,
    }

    for country_idx, country in enumerate(COUNTRIES):
        for i, date in enumerate(dates):
            seasonal = 1 + 0.08 * np.sin(2 * np.pi * (date.month - 1) / 12)
            trend = 1 + 0.012 * i
            revenue = base[country] * seasonal * trend
            revenue += country_idx * 350 + (i % 7) * 75
            rows.append({
                "date": date.strftime("%Y-%m-%d"),
                "country": country,
                "revenue": round(float(revenue), 2),
            })

    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False)
    return df

if __name__ == "__main__":
    ingest_data()
    print(f"Data written to {DATA_PATH}")
