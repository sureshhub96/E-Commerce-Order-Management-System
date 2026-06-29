from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_cart_requires_login():

    response = client.get(
        "/api/v1/cart"
    )

    assert response.status_code == 401