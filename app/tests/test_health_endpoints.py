"""Tests for health, version, info, and openapi API endpoints."""

from fastapi.testclient import TestClient


class TestHealthEndpoints:
    """Health, version, info, openapi routes under /faas-graphql."""

    def test_get_health(self, client: TestClient) -> None:
        r = client.get("/faas-graphql/health")
        assert r.status_code == 200
        data = r.json()
        assert data["status"] == "ACTIVE"
        assert data["database"] is None

    def test_get_version(self, client: TestClient) -> None:
        r = client.get("/faas-graphql/version")
        assert r.status_code == 200
        data = r.json()
        assert "service" in data
        assert "version" in data

    def test_get_info(self, client: TestClient) -> None:
        r = client.get("/faas-graphql/info")
        assert r.status_code == 200
        data = r.json()
        assert "service" in data
        assert "description" in data
        assert "features" in data

    def test_get_openapi(self, client: TestClient) -> None:
        r = client.get("/faas-graphql/openapi")
        assert r.status_code == 200
        data = r.json()
        assert "paths" in data or "openapi" in data
