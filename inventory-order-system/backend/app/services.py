"""Business logic: mock payment + order placement."""
import uuid
from datetime import datetime, timezone

from fastapi import HTTPException

from .data import ORDERS, PRODUCTS, STORE_LOCK


def get_product_or_404(product_id: int) -> dict:
    product = PRODUCTS.get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    return product


def mock_payment(amount: float, method: str, simulate_failure: bool) -> dict:
    """Fake payment gateway. No real money, no external calls."""
    status = "failed" if simulate_failure else "success"
    return {
        "payment_id": "PAY-" + uuid.uuid4().hex[:8].upper(),
        "method": method,
        "amount": amount,
        "status": status,
    }


def place_order(product_id: int, quantity: int, method: str, simulate_failure: bool) -> dict:
    with STORE_LOCK:  # makes the whole sequence atomic
        # 1. product must exist
        product = get_product_or_404(product_id)

        # 2. verify stock
        if product["stock"] < quantity:
            raise HTTPException(
                status_code=409,
                detail=f"Insufficient stock for '{product['name']}': "
                       f"requested {quantity}, available {product['stock']}",
            )

        # 3. mock payment
        total = round(product["price"] * quantity, 2)
        payment = mock_payment(total, method, simulate_failure)
        if payment["status"] != "success":
            raise HTTPException(status_code=402, detail="Payment failed. Stock was not changed.")

        # 4. reduce inventory (only reached if stock + payment are OK)
        product["stock"] -= quantity

        # 5. save and return the order
        order = {
            "order_id": "ORD-" + uuid.uuid4().hex[:8].upper(),
            "product_id": product["id"],
            "product_name": product["name"],
            "quantity": quantity,
            "unit_price": product["price"],
            "total_amount": total,
            "status": "confirmed",
            "payment": payment,
            "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        ORDERS[order["order_id"]] = order
        return order
