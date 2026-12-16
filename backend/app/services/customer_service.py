
from sqlalchemy.orm import Session
from app.services.security import verify_password
from app.models.customer import Customer
from app.schemas.customer import CustomerCreate
from app.services.security import hash_password


# Get customer by email
def get_customer_by_email(db: Session, email: str):
    return db.query(Customer).filter(
        Customer.email == email
    ).first()


# Get customer by ID
def get_customer_by_id(db: Session, customer_id: int):
    return db.query(Customer).filter(
        Customer.id == customer_id
    ).first()


# Get all customers
def get_all_customers(db: Session):
    return db.query(Customer).all()


# Register a new customer
def create_customer(db: Session, customer_data: CustomerCreate):

    existing_customer = get_customer_by_email(
        db,
        customer_data.email
    )

    if existing_customer:
        return None

    hashed_password = hash_password(customer_data.password)

    new_customer = Customer(
        full_name=customer_data.full_name,
        email=customer_data.email,
        hashed_password=hashed_password,
        phone=customer_data.phone
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return new_customer



# Authenticate customer during login
def authenticate_customer(
    db: Session,
    email: str,
    password: str
):
    customer = get_customer_by_email(db, email)

    if customer is None:
        return None

    if not verify_password(
        password,
        customer.hashed_password
    ):
        return None

    return customer
