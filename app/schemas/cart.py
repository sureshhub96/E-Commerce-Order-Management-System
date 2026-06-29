from pydantic import BaseModel, Field, ConfigDict


class CartCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class CartResponse(BaseModel):
    id: int
    product_id: int
    quantity: int

    model_config = ConfigDict(from_attributes=True)