from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user

from app.schemas.cart import CartCreate

from app.services.cart_service import (
    add_to_cart,
    get_cart,
    remove_from_cart
)

router = APIRouter(
    prefix="/api/v1/cart",
    tags=["Shopping Cart"]
)


# ==========================
# Add Product to Cart
# ==========================
@router.post("/add")
def add_product_to_cart(
    cart: CartCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return add_to_cart(
        db=db,
        current_user=current_user,
        cart=cart
    )


# ==========================
# View Cart
# ==========================
@router.get("/")
def view_cart(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_cart(
        db=db,
        current_user=current_user
    )


# ==========================
# Remove Product from Cart
# ==========================
@router.delete("/remove/{product_id}")
def remove_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return remove_from_cart(
        db=db,
        current_user=current_user,
        product_id=product_id
    )