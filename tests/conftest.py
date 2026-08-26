import os
import pytest

os.environ["TEST_MODE"] = "1"

from app.config import DATA_PATH, MODEL_PATH
from scripts.data_ingestion import ingest_data
from scripts.train import main as train_main

@pytest.fixture(scope="session", autouse=True)
def prepare_test_environment():
    ingest_data(DATA_PATH)
    train_main()
    yield
