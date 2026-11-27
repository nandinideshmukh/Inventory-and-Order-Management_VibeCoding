import pytest

from app import data
from .conftest import order_body


def stock_of(client, pid):
    return client.get(f"/api/products/{pid}").json()["stock"]


# ---------- successful orders ----------
def test_successful_order_returns_details_and_reduces_stock(client):
    res = client.post("/api/orders", json=order_body(1, 3))
    assert res.status_code == 201
    o = res.json()
    assert o["order_id"].startswith("ORD-")
    assert o["product_name"] == "Wireless Mouse"
    assert o["quantity"] == 3
    assert o["unit_price"] == 799.0
    assert o["total_amount"] == 2397.0
    assert o["status"] == "confirmed"
    assert o["payment"]["status"] == "success"
    assert o["payment"]["amount"] == o["total_amount"]
    assert stock_of(client, 1) == 25 - 3


def test_ordering_exactly_the_available_stock_works(client):
    assert client.post("/api/orders", json=order_body(4, 4)).status_code == 201
    assert stock_of(client, 4) == 0


@pytest.mark.parametrize("method", ["card", "upi", "cod"])
def test_all_payment_methods_are_accepted(client, method):
    res = client.post("/api/orders", json=order_body(1, 1, payment_method=method))
    assert res.status_code == 201
    assert res.json()["payment"]["method"] == method


def test_consecutive_orders_keep_reducing_stock(client):
    client.post("/api/orders", json=order_body(2, 4))
    client.post("/api/orders", json=order_body(2, 5))
    assert stock_of(client, 2) == 1


# ---------- stock verification ----------
def test_order_above_stock_is_rejected_and_stock_unchanged(client):
    res = client.post("/api/orders", json=order_body(4, 5))
    assert res.status_code == 409
    assert "insufficient stock" in res.json()["detail"].lower()
    assert stock_of(client, 4) == 4
    assert client.get("/api/orders").json() == []


def test_out_of_stock_product_cannot_be_ordered(client):
    res = client.post("/api/orders", json=order_body(5, 1))
    assert res.status_code == 409


def test_cannot_order_after_stock_is_used_up(client):
    client.post("/api/orders", json=order_body(4, 4))
    assert client.post("/api/orders", json=order_body(4, 1)).status_code == 409


# ---------- mock payment ----------
def test_failed_payment_returns_402_and_keeps_stock_and_orders_clean(client):
    res = client.post("/api/orders", json=order_body(1, 2, simulate_payment_failure=True))
    assert res.status_code == 402
    assert "payment failed" in res.json()["detail"].lower()
    assert stock_of(client, 1) == 25
    assert client.get("/api/orders").json() == []


# ---------- validation ----------
@pytest.mark.parametrize("qty", [0, -1, 101])
def test_invalid_quantity_is_rejected(client, qty):
    assert client.post("/api/orders", json=order_body(1, qty)).status_code == 422
    assert stock_of(client, 1) == 25


def test_unknown_product_returns_404(client):
    assert client.post("/api/orders", json=order_body(999, 1)).status_code == 404


def test_invalid_payment_method_is_rejected(client):
    res = client.post("/api/orders", json=order_body(1, 1, payment_method="bitcoin"))
    assert res.status_code == 422


@pytest.mark.parametrize("body", [{}, {"product_id": 1}, {"quantity": 1}, {"product_id": "x", "quantity": 1}])
def test_missing_or_malformed_fields_are_rejected(client, body):
    assert client.post("/api/orders", json=body).status_code == 422


# ---------- reading orders ----------
def test_get_order_by_id(client):
    created = client.post("/api/orders", json=order_body(3, 2)).json()
    res = client.get(f"/api/orders/{created['order_id']}")
    assert res.status_code == 200
    assert res.json() == created


def test_get_unknown_order_returns_404(client):
    assert client.get("/api/orders/ORD-NOPE").status_code == 404


def test_list_orders_is_newest_first(client):
    first = client.post("/api/orders", json=order_body(1, 1)).json()
    second = client.post("/api/orders", json=order_body(2, 1)).json()
    ids = [o["order_id"] for o in client.get("/api/orders").json()]
    assert ids == [second["order_id"], first["order_id"]]


def test_order_ids_are_unique(client):
    ids = {client.post("/api/orders", json=order_body(1, 1)).json()["order_id"] for _ in range(10)}
    assert len(ids) == 10
