
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.payment import PaymentCreate, PaymentResponse
from app.services import payment_service


router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


# Process payment
@router.post("/process", response_model=PaymentResponse)
def process_payment(
    payment_data: PaymentCreate,
    db: Session = Depends(get_db)
):
    payment = payment_service.process_payment(
        db,
        payment_data.order_id,
        payment_data.payment_method
    )

    if payment is None:
        raise HTTPException(
            status_code=400,
            detail="Payment could not be processed"
        )

    return payment


# Get all payments
@router.get("/", response_model=list[PaymentResponse])
def get_payments(db: Session = Depends(get_db)):
    return payment_service.get_all_payments(db)


# Get payment by ID
@router.get("/{payment_id}", response_model=PaymentResponse)
def get_payment(
    payment_id: int,
    db: Session = Depends(get_db)
):
    payment = payment_service.get_payment_by_id(
        db, payment_id
    )

    if payment is None:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    return payment
