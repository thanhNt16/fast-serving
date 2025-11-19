from fastapi.testclient import TestClient
from src.entrypoints.api.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_predict_endpoint_positive():
    response = client.post(
        "/api/v1/predict", json={"text": "This is a great product"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["label"] == "POSITIVE"
    assert data["score"] > 0.9

def test_predict_endpoint_negative():
    response = client.post(
        "/api/v1/predict", json={"text": "This is terrible"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["label"] == "NEGATIVE"

def test_predict_endpoint_empty():
    response = client.post("/api/v1/predict", json={"text": ""})
    assert response.status_code == 422
