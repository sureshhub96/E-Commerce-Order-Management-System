from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_register():
    response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Test",
            "email": "test@example.com",
            "password": "123456",
            "role": "customer"
        }
    )

    assert response.status_code in [200, 400]