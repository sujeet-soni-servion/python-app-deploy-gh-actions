from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_login_and_read_profile():
    login = client.post("/auth/token", data={"username": "sujeet", "password": "temptation123"})
    assert login.status_code == 200

    token = login.json()["access_token"]
    me = client.get("/auth/staff/me", headers={"Authorization": f"Bearer {token}"})
    assert me.json()["username"] == "sujeet"


def test_bad_credentials_are_rejected():
    login = client.post("/auth/token", data={"username": "sujeet", "password": "wrong"})
    assert login.status_code == 401

    me = client.get("/auth/staff/me", headers={"Authorization": "Bearer not-a-token"})
    assert me.status_code == 401


def test_menu_item_lifecycle():
    created = client.post("/menu/", json={"name": "Scone", "price": 3.5})
    assert created.status_code == 201
    url = f"/menu/{created.json()['id']}"

    assert client.get(url).json()["name"] == "Scone"
    assert client.put(url, json={"name": "Scone", "price": 4.0}).json()["price"] == 4.0
    assert client.patch(url, json={"available": False}).json()["available"] is False
    assert client.delete(url).status_code == 204
    assert client.get(url).status_code == 404
    assert len(client.get("/menu/").json()) == 2


def test_customer_create_and_read():
    payload = {"name": "Test User", "phone": "9999999999", "password": "password123"}
    created = client.post("/customer/", json=payload)
    assert created.status_code == 201
    assert "password" not in created.json()

    assert client.get(f"/customer/{created.json()['id']}").json()["name"] == "Test User"
    assert client.get("/customer/999").status_code == 404


def test_order_create_and_list():
    order = {
        "customer": {"name": "Test User", "phone": "9999999999"},
        "items": [{"name": "Croissant", "quantity": 2, "price": 2.5}],
    }
    assert client.post("/order/", json=order).json()["total_amount"] == 5.0
    assert client.get("/order/").json()["db_connected"] is True
