from pydantic import BaseModel, Field
# Add product to cart
class CartItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)

# Update cart item quantity
class CartItemUpdate(BaseModel):
    quantity: int = Field(gt=0)
