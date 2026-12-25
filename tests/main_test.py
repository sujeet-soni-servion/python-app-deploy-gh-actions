from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home():
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.json() == {"message": "Welcome Temptation App!!"}
