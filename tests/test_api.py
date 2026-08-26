import os
import pytest
from app.api import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"

def test_country_prediction_api(client):
    response = client.post(
        "/predict?date=2026-01-01&duration=2&country=India"
    )
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 2
    assert all(row["country"] == "India" for row in data)

def test_all_country_prediction_api(client):
    response = client.post("/predict?date=2026-01-01&duration=1")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 6

def test_missing_date(client):
    response = client.post("/predict?duration=1")
    assert response.status_code == 400
