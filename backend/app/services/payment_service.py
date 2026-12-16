
from sqlalchemy.orm import Session

from app.models.payment import Payment


# Get payment by ID
def get_payment_by_id(db: Session, payment_id: int):
    return db.query(Payment).filter(
        Payment.id == payment_id
    ).first()


# Get all payments
def get_all_payments(db: Session):
    return db.query(Payment).all()


# Get payment by order ID
def get_payment_by_order_id(db: Session, order_id: int):
    return db.query(Payment).filter(
        Payment.order_id == order_id
    ).first()




import uuid

from app.models.order import Order


# Process order payment
def process_payment(
    db: Session,
    order_id: int,
    payment_method: str
):
    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if order is None:
        return None

    if order.status != "Pending":
        return None

    existing_payment = get_payment_by_order_id(
        db,
        order_id
    )

    if existing_payment:
        return None

    allowed_methods = ["UPI", "Card", "Cash on Delivery"]

    if payment_method not in allowed_methods:
        return None

    new_payment = Payment(
        order_id=order.id,
        amount=order.total_amount,
        payment_method=payment_method,
        payment_status="Success",
        transaction_reference=str(uuid.uuid4())
    )

    if payment_method != "Cash on Delivery":
        order.status = "Paid"

    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return new_payment
