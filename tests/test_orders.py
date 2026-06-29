from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_orders_requires_login():

    response = client.get(
        "/api/v1/orders"
    )

    assert response.status_code == 401