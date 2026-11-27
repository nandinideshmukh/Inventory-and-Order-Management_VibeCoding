from fastapi import APIRouter

from ..data import PRODUCTS
from ..schemas import Product
from ..services import get_product_or_404

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("", response_model=list[Product])
def list_products():
    return list(PRODUCTS.values())


@router.get("/{product_id}", response_model=Product)
def get_product(product_id: int):
    return get_product_or_404(product_id)
