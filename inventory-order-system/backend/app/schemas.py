from typing import Literal
from pydantic import BaseModel, Field


class Product(BaseModel):
    id: int
    name: str
    price: float
    stock: int
    category: str
    description: str
    emoji: str
    rating: float
    reviews: int


class OrderCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, le=100, description="Units to buy (1-100)")
    payment_method: Literal["card", "upi", "cod"] = "card"
    simulate_payment_failure: bool = False  # lets you test the failure path


class Payment(BaseModel):
    payment_id: str
    method: str
    amount: float
    status: Literal["success", "failed"]


class Order(BaseModel):
    order_id: str
    product_id: int
    product_name: str
    quantity: int
    unit_price: float
    total_amount: float
    status: Literal["confirmed"]
    payment: Payment
    created_at: str
