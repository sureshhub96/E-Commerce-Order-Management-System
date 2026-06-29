from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.models.order import Order
from app.schemas.payment import PaymentCreate


def create_payment(
    db: Session,
    order_id: int,
    payment: PaymentCreate,
    current_user
):
    # Check Order
    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    # Prevent duplicate payment
    existing_payment = db.query(Payment).filter(
        Payment.order_id == order_id
    ).first()

    if existing_payment:
        raise HTTPException(
            status_code=400,
            detail="Payment already exists for this order."
        )

    # Validate amount
    if payment.amount != order.total_amount:
        raise HTTPException(
            status_code=400,
            detail="Payment amount must match order total."
        )

    new_payment = Payment(
        order_id=order.id,
        amount=payment.amount,
        payment_method=payment.payment_method,
        payment_status="Success"
    )

    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return {
        "message": "Payment Successful",
        "payment": new_payment
    }


def get_payment(
    db: Session,
    payment_id: int
):
    payment = db.query(Payment).filter(
        Payment.id == payment_id
    ).first()

    if not payment:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    return payment