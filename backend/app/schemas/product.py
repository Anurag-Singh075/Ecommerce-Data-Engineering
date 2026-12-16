
from pydantic import BaseModel, Field


# Product creation schema
class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    description: str | None = None
    price: float = Field(gt=0)
    category: str
    stock_quantity: int = Field(ge=0)
    image_url: str | None = None


# Product response schema
class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    price: float
    category: str
    stock_quantity: int
    image_url: str | None = None




from pydantic import BaseModel, Field, ConfigDict


# Product creation schema
class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    description: str | None = None
    price: float = Field(gt=0)
    category: str
    stock_quantity: int = Field(ge=0)
    image_url: str | None = None


# Product response schema
class ProductResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None = None
    price: float
    category: str
    stock_quantity: int
    image_url: str | None = None
