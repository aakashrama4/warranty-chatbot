import json

import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home_page_renders(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Warranty AI" in response.data


def test_invalid_json_request_returns_safe_payload(client):
    response = client.post("/ask", data="not-json", content_type="application/json")
    assert response.status_code == 200
    payload = response.get_json()
    assert "answer" in payload
    assert "chart" in payload
    assert isinstance(payload["answer"], str)


def test_chart_payload_is_json_serializable(client):
    response = client.post("/ask", json={"query": "Which parts fail most?"})
    assert response.status_code == 200
    payload = response.get_json()
    assert payload["chart"] is not None
    json.dumps(payload["chart"])
