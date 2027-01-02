import pytest
from app import app, state


@pytest.fixture
def client():
    app.config["TESTING"] = True
    state["count"] = 0
    with app.test_client() as client:
        yield client


def test_home_page(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"Counter Demo App" in res.data


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "healthy"


def test_increment(client):
    res = client.post("/increment")