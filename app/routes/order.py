from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.utils.role_checker import admin_only

from app.schemas.order import OrderStatusUpdate

from app.services.order_service import (
    create_order,
    get_orders,
    get_order_by_id,
    update_order_status,
    delete_order
)

router = APIRouter(
    prefix="/api/v1/orders",
    tags=["Orders"]
)


# ==========================================
# Create Order (Customer)
# ==========================================
@router.post("/")
def place_order(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return create_order(
        db=db,
        current_user=current_user
    )


# ==========================================
# Get Orders
# Admin -> All Orders
# Customer -> Own Orders
# ==========================================
@router.get("/")
def read_orders(
    status: str = Query(None),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_orders(
        db=db,
        current_user=current_user,
        status_filter=status
    )


# ==========================================
# Get Order By ID
# ==========================================
@router.get("/{order_id}")
def read_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_order_by_id(
        order_id=order_id,
        db=db,
        current_user=current_user
    )


# ==========================================
# Update Order Status (Admin Only)
# ==========================================
@router.put("/{order_id}/status")
def change_order_status(
    order_id: int,
    order_status: OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    return update_order_status(
        order_id=order_id,
        status=order_status.order_status,
        db=db
    )


# ==========================================
# Delete Order (Admin Only)
# ==========================================
@router.delete("/{order_id}")
def remove_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    return delete_order(
        order_id=order_id,
        db=db
    )