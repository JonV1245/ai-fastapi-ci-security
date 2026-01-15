from fastapi.testclient import TestClient

from app.main import app
from app.routers import customers


def setup_function():
    # Reset in-memory store for each test
    customers.CUSTOMERS.clear()
    customers.NEXT_ID = 1


def test_create_and_list_customers():
    client = TestClient(app)

    payload = {"name": "Jane Doe", "email": "jane@example.com", "phone": "555-111-2222"}
    create = client.post("/customers/", json=payload)
    assert create.status_code == 201
    created = create.json()
    assert created["id"] == 1
    assert created["name"] == "Jane Doe"

    lst = client.get("/customers/")
    assert lst.status_code == 200
    data = lst.json()
    assert len(data) == 1
    assert data[0]["id"] == 1


def test_get_update_delete_customer():
    client = TestClient(app)

    create = client.post("/customers/", json={"name": "John"})
    assert create.status_code == 201
    cid = create.json()["id"]

    get1 = client.get(f"/customers/{cid}")
    assert get1.status_code == 200

    upd = client.put(f"/customers/{cid}", json={"name": "John Updated"})
    assert upd.status_code == 200
    assert upd.json()["name"] == "John Updated"

    delete = client.delete(f"/customers/{cid}")
    assert delete.status_code == 200

    get2 = client.get(f"/customers/{cid}")
    assert get2.status_code == 404
