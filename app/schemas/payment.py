from pydantic import BaseModel, Field


class PaymentCreate(BaseModel):
    amount: float = Field(..., gt=0)
    payment_method: str


class PaymentResponse(BaseModel):
    id: int
    order_id: int
    amount: float
    payment_method: str
    payment_status: str

    class Config:
        from_attributes = True