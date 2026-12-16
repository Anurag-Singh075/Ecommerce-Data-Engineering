
from sqlalchemy.orm import Session

from app.models.order import Order


# Get order by ID
def get_order_by_id(db: Session, order_id: int):
    return db.query(Order).filter(
        Order.id == order_id
    ).first()


# Get all orders
def get_all_orders(db: Session):
    return db.query(Order).all()


# Get orders by customer ID
def get_customer_orders(db: Session, customer_id: int):
    return db.query(Order).filter(
        Order.customer_id == customer_id
    ).all()



from app.models.customer import Customer
from app.models.product import Product
from app.models.order import Order, OrderItem


# Create a new order
def create_order(
    db: Session,
    customer_id: int,
    items: list,
    shipping_address: str
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if customer is None:
        return None

    order_items = []
    total_amount = 0

    for item in items:
        product = db.query(Product).filter(
            Product.id == item.product_id
        ).first()

        if product is None:
            return None

        if product.stock_quantity < item.quantity:
            return None

        subtotal = product.price * item.quantity
        total_amount += subtotal

        order_items.append(
            OrderItem(
                product_id=product.id,
                quantity=item.quantity,
                price=product.price
            )
        )

    new_order = Order(
        customer_id=customer_id,
        total_amount=total_amount,
        shipping_address=shipping_address,
        status="Pending",
        items=order_items
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order



# Update order status
def update_order_status(
    db: Session,
    order_id: int,
    new_status: str
):
    order = get_order_by_id(db, order_id)

    if order is None:
        return None

    allowed_statuses = [
        "Pending",
        "Paid",
        "Processing",
        "Shipped",
        "Delivered",
        "Cancelled"
    ]

    if new_status not in allowed_statuses:
        return None

    order.status = new_status

    db.commit()
    db.refresh(order)

    return order
