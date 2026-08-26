import pandas as pd
from app.config import DATA_PATH, MODEL_PATH
from app.model import load_model, predict

def test_model_loads():
    model = load_model(MODEL_PATH)
    assert hasattr(model, "predict")

def test_country_prediction():
    model = load_model(MODEL_PATH)
    result = predict(model, "2026-01-01", 2, "India")
    assert len(result) == 2
    assert result["country"].eq("India").all()
    assert result["prediction"].notna().all()

def test_all_country_prediction():
    model = load_model(MODEL_PATH)
    result = predict(model, "2026-01-01", 1)
    assert len(result) == 6
    assert result["country"].nunique() == 6

def test_unknown_country_rejected():
    model = load_model(MODEL_PATH)
    try:
        predict(model, "2026-01-01", 1, "Atlantis")
    except ValueError as exc:
        assert "Unknown country" in str(exc)
    else:
        raise AssertionError("Unknown country should fail")
