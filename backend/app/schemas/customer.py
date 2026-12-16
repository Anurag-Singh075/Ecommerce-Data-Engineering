
from pydantic import BaseModel, Field, ConfigDict


# Customer registration
class CustomerCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: str
    password: str = Field(min_length=8)
    phone: str | None = None


# Customer login
class CustomerLogin(BaseModel):
    email: str
    password: str


# Customer response
class CustomerResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: str
    phone: str | None = None
