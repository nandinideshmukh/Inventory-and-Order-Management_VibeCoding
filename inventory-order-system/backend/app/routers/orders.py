from fastapi import APIRouter, HTTPException

from ..data import ORDERS
from ..schemas import Order, OrderCreate
from ..services import place_order

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("", response_model=Order, status_code=201)
def create_order(body: OrderCreate):
    return place_order(body.product_id, body.quantity,
                       body.payment_method, body.simulate_payment_failure)


@router.get("", response_model=list[Order])
def list_orders():
    return list(reversed(ORDERS.values()))  # newest first


@router.get("/{order_id}", response_model=Order)
def get_order(order_id: str):
    order = ORDERS.get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
    return order
