import pytest

from app import create_app
from config import TestConfig


@pytest.fixture
def client():
    """Create a Flask test client for each test."""
    app = create_app(TestConfig)

    with app.test_client() as test_client:
        yield test_client


def test_homepage_returns_success(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.content_type.startswith("text/html")
    assert b"Personal Care Intelligence" in response.data

def test_health_endpoint_returns_success(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_unknown_route_returns_404(client):
    response = client.get("/this-route-does-not-exist")

    assert response.status_code == 404