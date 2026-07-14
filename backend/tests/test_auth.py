from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_auth_endpoint_accepts_demo_credentials() -> None:
    response = client.post(
        "/api/auth",
        json={"username": "admin", "password": "admin123"},
    )

    assert response.status_code == 200
    assert response.json()["authenticated"] is True
