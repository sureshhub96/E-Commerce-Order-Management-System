from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List


class OrderCreate(BaseModel):
    pass


class OrderItemResponse(BaseModel):
    product_id: int
    quantity: int
    price: float

    model_config = ConfigDict(from_attributes=True)


class OrderResponse(BaseModel):
    id: int
    customer_id: int
    total_amount: float
    order_status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class OrderStatusUpdate(BaseModel):
    order_status: str