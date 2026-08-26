# AI Enterprise Model Deployment — Capstone Starter

This repository is an original, runnable starter implementation designed around the
peer-review criteria for an enterprise ML deployment capstone.

> Important: This is a starter/template implementation, not an official Coursera
> solution. Replace the sample data, assumptions, model results, and narrative with
> your own course work before submission and follow the Coursera Honor Code.

## Project goal

Forecast monthly revenue for a requested country or for all countries combined.

## Peer-review coverage

- API unit tests: `tests/test_api.py`
- Model unit tests: `tests/test_model.py`
- Logging unit tests: `tests/test_logging.py`
- One-command test runner: `run_tests.sh`
- Performance monitoring: `/metrics` endpoint and `app/monitoring.py`
- Test/production isolation: `TEST_MODE=1` uses a separate test log
- Country/all-country prediction: `POST /predict?date=YYYY-MM-DD&duration=N&country=...`
- Automated data ingestion: `scripts/data_ingestion.py`
- Multiple models: Linear Regression baseline + Random Forest
- EDA visualizations: `scripts/eda.py`
- Docker: `Dockerfile`
- Model-vs-baseline visualization: `scripts/compare_models.py`

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python -m scripts.data_ingestion
python -m scripts.train
python -m scripts.eda
python -m scripts.compare_models

./run_tests.sh
python run_app.py
```

The API is available at `http://127.0.0.1:3000`.

Example:

```bash
curl -X POST "http://127.0.0.1:3000/predict?date=2026-01-01&duration=3&country=India"
curl -X POST "http://127.0.0.1:3000/predict?date=2026-01-01&duration=3"
curl "http://127.0.0.1:3000/metrics"
```

## Docker

```bash
docker build -t ai-capstone .
docker run --rm -p 3000:3000 ai-capstone
```

## Repository layout

```text
app/
  api.py
  config.py
  logging_config.py
  model.py
  monitoring.py
data/
  sample_revenue.csv
models/
  .gitkeep
notebooks/
  README.md
scripts/
  data_ingestion.py
  train.py
  eda.py
  compare_models.py
tests/
  conftest.py
  test_api.py
  test_logging.py
  test_model.py
Dockerfile
requirements.txt
run_app.py
run_tests.sh
```
# ai_enterprise_capstone_starter
