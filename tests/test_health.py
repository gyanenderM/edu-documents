import json

from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


def test_REQ_006_health_returns_200_with_service_name():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["service"] == "edu-documents"


def test_REQ_006_service_key_appears_exactly_once():
    pairs = json.loads(client.get("/health").text, object_pairs_hook=list)
    assert [value for key, value in pairs if key == "service"] == ["edu-documents"]


def test_REQ_006_health_payload_keeps_existing_keys_and_adds_nothing_else():
    assert client.get("/health").json() == {
        "ok": True,
        "service": "edu-documents",
        "consumes": ["grade.posted"],
    }


def test_REQ_006_health_needs_no_credentials_body_or_query():
    response = client.get("/health", headers={})
    assert response.status_code == 200
    route = next(r for r in main.app.routes if getattr(r, "path", None) == "/health")
    assert route.dependant.dependencies == []


def test_REQ_007_health_reads_service_name_from_single_constant(monkeypatch):
    assert main.SERVICE_NAME == "edu-documents"
    monkeypatch.setattr(main, "SERVICE_NAME", "renamed-service")
    assert client.get("/health").json()["service"] == "renamed-service"
