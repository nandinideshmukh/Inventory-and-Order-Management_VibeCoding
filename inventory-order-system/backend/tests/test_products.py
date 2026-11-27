from app import data


def test_list_products_returns_all_seed_products(client):
    res = client.get("/api/products")
    assert res.status_code == 200
    items = res.json()
    assert len(items) == len(data.SEED_PRODUCTS)
    assert {"id", "name", "price", "stock"} <= set(items[0])


def test_get_product_details(client):
    res = client.get("/api/products/2")
    assert res.status_code == 200
    body = res.json()
    assert body["name"] == "Mechanical Keyboard"
    assert body["price"] == 3499.0
    assert body["stock"] == 10
    assert body["category"] and body["description"]


def test_get_unknown_product_returns_404(client):
    res = client.get("/api/products/999")
    assert res.status_code == 404
    assert "not found" in res.json()["detail"].lower()


def test_product_id_must_be_a_number(client):
    assert client.get("/api/products/abc").status_code == 422


def test_out_of_stock_product_is_still_viewable(client):
    res = client.get("/api/products/5")
    assert res.status_code == 200
    assert res.json()["stock"] == 0
