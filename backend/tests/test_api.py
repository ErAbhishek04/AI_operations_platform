import json
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_plan_endpoint_returns_rich_payload() -> None:
    response = client.post(
        "/api/plan",
        json={"prompt": "Why did complaints increase in Pune last month?"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["goal"].startswith("Why did complaints")
    assert payload["plan"]
    assert payload["evidence"]
    assert payload["report"].startswith("# Report")
    assert payload["security"]["safe"] is True
