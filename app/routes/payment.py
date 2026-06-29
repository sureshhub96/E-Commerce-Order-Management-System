from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.utils.role_checker import admin_only

from app.schemas.payment import PaymentCreate

from app.services.payment_service import (
    create_payment,
    get_payment
)

router = APIRouter(
    prefix="/api/v1/payments",
    tags=["Payments"]
)


# ==========================================
# Make Payment
# ==========================================
@router.post("/{order_id}")
def pay_order(
    order_id: int,
    payment: PaymentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return create_payment(
        db=db,
        order_id=order_id,
        payment=payment,
        current_user=current_user
    )


# ==========================================
# Get Payment Details
# ==========================================
@router.get("/{payment_id}")
def payment_details(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    return get_payment(
        db=db,
        payment_id=payment_id
    )