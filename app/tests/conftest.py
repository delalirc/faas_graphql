"""Pytest configuration for faas_graphql.

Sets default ``os.environ`` before imports that load ``app.config``.
"""

import os

os.environ.setdefault("environment", "test")
os.environ.setdefault("VERSION", "v0.0.0_test")

import pytest  # noqa: E402


@pytest.fixture
def client():
    """FastAPI ``TestClient`` (loads ``create_app`` on first use)."""
    from fastapi.testclient import TestClient

    from app.config.fastapi_app import create_app

    return TestClient(create_app())
