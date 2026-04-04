import pytest

pytest.importorskip("fastapi")
from fastapi.testclient import TestClient

from jarvis.api import app


def test_home_page_loads():
    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200
    assert "Jarvis" in response.text


def test_health_endpoint():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
