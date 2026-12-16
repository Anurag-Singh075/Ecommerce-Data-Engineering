
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.order import OrderCreate
from app.services import order_service


router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


# Create a new order
@router.post("/")
def create_order(
    order_data: OrderCreate,
    db: Session = Depends(get_db)
):
    order = order_service.create_order(
        db,
        order_data.customer_id,
        order_data.items,
        order_data.shipping_address
    )

    if order is None:
        raise HTTPException(
            status_code=400,
            detail="Unable to create order. Check customer, products and stock."
        )

    return {
        "order_id": order.id,
        "customer_id": order.customer_id,
        "total_amount": order.total_amount,
        "shipping_address": order.shipping_address,
        "status": order.status,
        "items": [
            {
                "product_id": item.product_id,
                "product_name": item.product.name,
                "price": item.price,
                "quantity": item.quantity,
                "subtotal": item.price * item.quantity
            }
            for item in order.items
        ]
    }


# Get all orders
@router.get("/")
def get_orders(db: Session = Depends(get_db)):
    return order_service.get_all_orders(db)


# Get order by ID
@router.get("/{order_id}")
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    order = order_service.get_order_by_id(
        db, order_id
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order


# Get customer orders
@router.get("/customer/{customer_id}")
def get_customer_orders(
    customer_id: int,
    db: Session = Depends(get_db)
):
    return order_service.get_customer_orders(
        db, customer_id
    )


# Update order status
@router.put("/{order_id}/status")
def update_order_status(
    order_id: int,
    new_status: str,
    db: Session = Depends(get_db)
):
    order = order_service.update_order_status(
        db, order_id, new_status
    )

    if order is None:
        raise HTTPException(
            status_code=400,
            detail="Unable to update order status"
        )

    return {
        "message": "Order status updated",
        "order_id": order.id,
        "status": order.status
    }
