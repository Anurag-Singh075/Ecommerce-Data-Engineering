
from pydantic import BaseModel, ConfigDict


# Payment creation input
class PaymentCreate(BaseModel):
    order_id: int
    payment_method: str


# Payment response
class PaymentResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    order_id: int
    amount: float
    payment_method: str
    payment_status: str
    transaction_reference: str | None = None
