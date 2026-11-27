import pytest
from fastapi.testclient import TestClient

from app import data
from app.main import app


@pytest.fixture(autouse=True)
def fresh_data():
    """Every test starts (and ends) with the original seed data."""
    data.reset()
    yield
    data.reset()


@pytest.fixture
def client():
    return TestClient(app)


def order_body(product_id=1, quantity=1, **extra):
    return {"product_id": product_id, "quantity": quantity, **extra}
