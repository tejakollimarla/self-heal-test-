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
    assert res.status_code == 200
    assert res.get_json()["count"] == 1
    res = client.post("/increment")
    assert res.get_json()["count"] == 2


def test_decrement(client):
    client.post("/increment")
    client.post("/increment")
    res = client.post("/decrement")
    assert res.status_code == 200
    assert res.get_json()["count"] == 1


def test_reset(client):
    client.post("/increment")
    client.post("/increment")
    res = client.post("/reset")
    assert res.status_code == 200
    assert res.get_json()["count"] == 0