from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_login_success():
    response = client.post("/login", json={"user_id": "ADM001", "password": "admin123"})
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"


def test_login_invalid_password():
    response = client.post("/login", json={"user_id": "ADM001", "password": "wrong"})
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid user ID or password"
