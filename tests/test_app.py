
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def create_incident(client):
    return client.post("/incidents", json={
        "title": "VPN connection failure",
        "priority": "high"
    })


def test_home(client):
    assert client.get("/").status_code == 200


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_create_incident(client):
    response = create_incident(client)
    assert response.status_code == 201
    assert response.json["status"] == "open"


def test_list_incidents(client):
    create_incident(client)
    response = client.get("/incidents")
    assert response.status_code == 200
    assert len(response.json) == 1


def test_get_incident(client):
    incident = create_incident(client).json
    response = client.get(f"/incidents/{incident['id']}")
    assert response.status_code == 200


def test_invalid_priority(client):
    response = client.post("/incidents", json={
        "title": "Network failure",
        "priority": "invalid"
    })
    assert response.status_code == 400


def test_missing_title(client):
    response = client.post("/incidents", json={
        "priority": "high"
    })
    assert response.status_code == 400


def test_update_incident(client):
    incident = create_incident(client).json

    response = client.patch(
        f"/incidents/{incident['id']}",
        json={"status": "resolved"}
    )

    assert response.status_code == 200
    assert response.json["status"] == "resolved"


def test_delete_incident(client):
    incident = create_incident(client).json
    response = client.delete(f"/incidents/{incident['id']}")
    assert response.status_code == 200


def test_incident_not_found(client):
    assert client.get("/incidents/999").status_code == 404
