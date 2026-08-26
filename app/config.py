from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
MODEL_DIR = ROOT / "models"
LOG_DIR = ROOT / "logs"
ARTIFACT_DIR = ROOT / "artifacts"

DATA_PATH = DATA_DIR / "sample_revenue.csv"
MODEL_PATH = MODEL_DIR / "revenue_model.joblib"
BASELINE_PATH = MODEL_DIR / "baseline_model.joblib"
TEST_LOG_PATH = LOG_DIR / "test_app.log"
PROD_LOG_PATH = LOG_DIR / "app.log"
