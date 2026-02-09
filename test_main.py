from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200

    body = response.json()
    assert body["status"] == "ok"
    assert body["app"] == "ProyectoApp1"


def test_metrics():
    response = client.get("/metrics")
    assert response.status_code == 200

    body = response.json()
    assert "requests_total" in body
    assert "uptime_seconds" in body
    assert "start_time" in body
