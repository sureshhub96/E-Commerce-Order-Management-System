from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.cart import Cart
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.product import Product


def create_order(db: Session, current_user):
    """
    Create an order from the current user's cart.
    """

    cart_items = (
        db.query(Cart)
        .filter(Cart.customer_id == current_user.id)
        .all()
    )

    if not cart_items:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cart is empty."
        )

    total_amount = 0

    try:
        # Validate stock
        for cart_item in cart_items:

            product = (
                db.query(Product)
                .filter(
                    Product.id == cart_item.product_id,
                    Product.is_active == True
                )
                .first()
            )

            if not product:
                raise HTTPException(
                    status_code=404,
                    detail=f"Product ID {cart_item.product_id} not found."
                )

            if product.stock < cart_item.quantity:
                raise HTTPException(
                    status_code=400,
                    detail=f"Insufficient stock for {product.name}."
                )

            total_amount += product.price * cart_item.quantity

        # Create Order
        order = Order(
            customer_id=current_user.id,
            total_amount=total_amount,
            order_status="Pending"
        )

        db.add(order)
        db.flush()

        # Create Order Items & Update Stock
        for cart_item in cart_items:

            product = (
                db.query(Product)
                .filter(Product.id == cart_item.product_id)
                .first()
            )

            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=cart_item.quantity,
                price=product.price
            )

            db.add(order_item)

            product.stock -= cart_item.quantity

        # Clear Cart
        (
            db.query(Cart)
            .filter(Cart.customer_id == current_user.id)
            .delete()
        )

        db.commit()

        return {
            "message": "Order placed successfully.",
            "order_id": order.id,
            "total_amount": total_amount,
            "status": order.order_status
        }

    except Exception:
        db.rollback()
        raise


def get_orders(
    db: Session,
    current_user,
    status_filter=None
):

    if current_user.role == "admin":

        query = db.query(Order)

    else:

        query = db.query(Order).filter(
            Order.customer_id == current_user.id
        )

    if status_filter:
        query = query.filter(
            Order.order_status == status_filter
        )

    return query.all()


def get_order_by_id(
    order_id: int,
    db: Session,
    current_user
):

    order = (
        db.query(Order)
        .filter(Order.id == order_id)
        .first()
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found."
        )

    if (
        current_user.role != "admin"
        and order.customer_id != current_user.id
    ):
        raise HTTPException(
            status_code=403,
            detail="Access denied."
        )

    items = (
        db.query(OrderItem)
        .filter(OrderItem.order_id == order.id)
        .all()
    )

    return {
        "order": order,
        "items": items
    }


def update_order_status(
    order_id: int,
    status: str,
    db: Session
):

    order = (
        db.query(Order)
        .filter(Order.id == order_id)
        .first()
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found."
        )

    allowed_status = [
        "Pending",
        "Confirmed",
        "Cancelled",
        "Delivered"
    ]

    if status not in allowed_status:
        raise HTTPException(
            status_code=400,
            detail="Invalid order status."
        )

    # Restore stock if cancelled
    if (
        order.order_status != "Cancelled"
        and status == "Cancelled"
    ):

        items = (
            db.query(OrderItem)
            .filter(OrderItem.order_id == order.id)
            .all()
        )

        for item in items:

            product = (
                db.query(Product)
                .filter(Product.id == item.product_id)
                .first()
            )

            if product:
                product.stock += item.quantity

    order.order_status = status

    db.commit()
    db.refresh(order)

    return order


def delete_order(
    order_id: int,
    db: Session
):

    order = (
        db.query(Order)
        .filter(Order.id == order_id)
        .first()
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found."
        )

    # Delete Order Items first
    (
        db.query(OrderItem)
        .filter(OrderItem.order_id == order.id)
        .delete()
    )

    db.delete(order)

    db.commit()

    return {
        "message": "Order deleted successfully."
    }