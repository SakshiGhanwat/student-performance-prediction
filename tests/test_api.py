
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "API is running"


def test_home():
    response = client.get("/")

    assert response.status_code == 200


def test_prediction():

    payload = {
        "study_hours": 5,
        "attendance": 85,
        "previous_marks": 70,
        "sleep_hours": 7
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200
    assert "predicted_marks" in response.json()


def test_invalid_input():

    payload = {
        "study_hours": 5,
        "attendance": 150,
        "previous_marks": 70,
        "sleep_hours": 7
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422
