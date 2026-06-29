from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_payment_requires_login():

    response = client.get(
        "/api/v1/payments/1"
    )

    assert response.status_code == 401