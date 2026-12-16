
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.cart import CartItemCreate, CartItemUpdate
from app.services import cart_service


router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


# Get customer cart
@router.get("/{customer_id}")
def get_cart(
    customer_id: int,
    db: Session = Depends(get_db)
):
    return cart_service.get_cart_details(db, customer_id)


# Add product to cart
@router.post("/{customer_id}/add")
def add_to_cart(
    customer_id: int,
    item: CartItemCreate,
    db: Session = Depends(get_db)
):
    cart = cart_service.add_item_to_cart(
        db,
        customer_id,
        item.product_id,
        item.quantity
    )

    if cart is None:
        raise HTTPException(
            status_code=400,
            detail="Unable to add product to cart"
        )

    return cart_service.get_cart_details(db, customer_id)


# Update cart item
@router.put("/{customer_id}/update/{product_id}")
def update_cart(
    customer_id: int,
    product_id: int,
    item: CartItemUpdate,
    db: Session = Depends(get_db)
):
    cart = cart_service.update_cart_item(
        db,
        customer_id,
        product_id,
        item.quantity
    )

    if cart is None:
        raise HTTPException(
            status_code=400,
            detail="Unable to update cart item"
        )

    return cart_service.get_cart_details(db, customer_id)


# Remove product from cart
@router.delete("/{customer_id}/remove/{product_id}")
def remove_from_cart(
    customer_id: int,
    product_id: int,
    db: Session = Depends(get_db)
):
    cart = cart_service.remove_cart_item(
        db, customer_id, product_id
    )

    if cart is None:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    return cart_service.get_cart_details(db, customer_id)


# Clear customer cart
@router.delete("/{customer_id}/clear")
def clear_cart(
    customer_id: int,
    db: Session = Depends(get_db)
):
    result = cart_service.clear_customer_cart(
        db, customer_id
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Cart not found"
        )

    return result
