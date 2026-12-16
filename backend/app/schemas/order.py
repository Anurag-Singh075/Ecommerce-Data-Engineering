
from pydantic import BaseModel, Field, ConfigDict


# Order item input
class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


# Order creation input
class OrderCreate(BaseModel):
    customer_id: int
    items: list[OrderItemCreate]
    shipping_address: str = Field(min_length=10)


# Order item response
class OrderItemResponse(BaseModel):
    product_id: int
    product_name: str
    price: float
    quantity: int
    subtotal: float


# Order response
class OrderResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    order_id: int
    customer_id: int
    items: list[OrderItemResponse]
    shipping_address: str
    total_amount: float
    status: str
