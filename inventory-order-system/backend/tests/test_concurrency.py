"""Many buyers at once must never oversell the stock."""
from concurrent.futures import ThreadPoolExecutor

from fastapi import HTTPException

from app import data
from app.services import place_order


def _try_buy(_):
    try:
        place_order(2, 1, "card", False)
        return "ok"
    except HTTPException as exc:
        return exc.status_code


def test_parallel_orders_never_oversell():
    assert data.PRODUCTS[2]["stock"] == 10
    with ThreadPoolExecutor(max_workers=20) as pool:
        results = list(pool.map(_try_buy, range(40)))

    assert results.count("ok") == 10
    assert results.count(409) == 30
    assert data.PRODUCTS[2]["stock"] == 0
    assert len(data.ORDERS) == 10
