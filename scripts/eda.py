import matplotlib.pyplot as plt
import pandas as pd
from app.config import DATA_PATH, ARTIFACT_DIR

def main():
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH, parse_dates=["date"])

    monthly = df.groupby("date", as_index=False)["revenue"].sum()
    plt.figure(figsize=(10, 5))
    plt.plot(monthly["date"], monthly["revenue"])
    plt.title("Total Monthly Revenue")
    plt.xlabel("Date")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(ARTIFACT_DIR / "eda_total_revenue.png")
    plt.close()

    country = df.groupby("country", as_index=False)["revenue"].mean()
    plt.figure(figsize=(9, 5))
    plt.bar(country["country"], country["revenue"])
    plt.xticks(rotation=35, ha="right")
    plt.title("Average Revenue by Country")
    plt.tight_layout()
    plt.savefig(ARTIFACT_DIR / "eda_country_revenue.png")
    plt.close()

if __name__ == "__main__":
    main()
