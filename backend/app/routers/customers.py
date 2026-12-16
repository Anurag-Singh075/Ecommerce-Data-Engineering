
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.customer import (
    CustomerCreate,
    CustomerLogin,
    CustomerResponse
)
from app.services import customer_service


router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


# Register customer
@router.post("/register", response_model=CustomerResponse)
def register_customer(
    customer_data: CustomerCreate,
    db: Session = Depends(get_db)
):
    customer = customer_service.create_customer(
        db, customer_data
    )

    if customer is None:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    return customer


# Customer login
@router.post("/login", response_model=CustomerResponse)
def login_customer(
    login_data: CustomerLogin,
    db: Session = Depends(get_db)
):
    customer = customer_service.authenticate_customer(
        db,
        login_data.email,
        login_data.password
    )

    if customer is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return customer


# Get all customers
@router.get("/", response_model=list[CustomerResponse])
def get_customers(db: Session = Depends(get_db)):
    return customer_service.get_all_customers(db)


# Get customer by ID
@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    customer = customer_service.get_customer_by_id(
        db, customer_id
    )

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer
