import pytest
from fastapi.testclient import TestClient

from api.main import app
from api.routers import costs, health


client = TestClient(app)


# Faux objets PostgreSQL : aucun vrai serveur n'est nécessaire.
class FakeCursor:
    def execute(self, query):
        pass

    def fetchone(self):
        return (1,)

    def close(self):
        pass


class FakeConnection:
    def cursor(self):
        return FakeCursor()

    def close(self):
        pass


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_database_health_success(monkeypatch):
    monkeypatch.setattr(
        health,
        "get_connection",
        lambda: FakeConnection()
    )

    response = client.get("/health/database")

    assert response.status_code == 200
    assert response.json()["database"] == "connected"


def test_database_health_failure(monkeypatch):
    def simulate_database_failure():
        raise RuntimeError("Database connection failed")

    monkeypatch.setattr(
        health,
        "get_connection",
        simulate_database_failure
    )

    response = client.get("/health/database")

    assert response.status_code == 503
    assert response.json()["detail"] == "Database is unavailable."


def test_total_cost_endpoint(monkeypatch):
    expected_data = [
        {"currency": "EUR", "total_cost": 1250.50}
    ]

    monkeypatch.setattr(
        costs,
        "get_total_cost",
        lambda: expected_data
    )

    response = client.get("/api/v1/costs/total")

    assert response.status_code == 200
    assert response.json() == expected_data


def test_top_resources_endpoint(monkeypatch):
    received_limits = []

    def fake_get_top_resources(limit):
        received_limits.append(limit)
        return [
    {
        "resource_id": "/subscriptions/sub-001/vm-01",
        "resource_name": "vm-production",
        "resource_group": "rg-production",
        "service_name": "Virtual Machines",
        "region": "westeurope",
        "currency": "EUR",
        "total_cost": 250.0,
    }
]

    monkeypatch.setattr(
        costs,
        "get_top_resources",
        fake_get_top_resources
    )

    response = client.get("/api/v1/costs/top-resources?limit=5")

    assert response.status_code == 200
    assert received_limits == [5]
    assert response.json()[0]["resource_name"] == "vm-production"


def test_top_resources_rejects_invalid_limit():
    response = client.get("/api/v1/costs/top-resources?limit=0")

    assert response.status_code == 422