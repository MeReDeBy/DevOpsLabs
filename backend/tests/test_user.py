from fastapi.testclient import TestClient
from user_backend.main import app

client = TestClient(app)

def test_create_user():
    response = client.post("/api/v1/users/", json={"name": "Test", "age": 25, "male": True})
    assert response.status_code == 201

def test_get_users():
    response = client.get("/api/v1/users/")
    assert response.status_code == 200

def test_get_user_not_found():
    response = client.get("/api/v1/users/9999")
    assert response.status_code == 404
