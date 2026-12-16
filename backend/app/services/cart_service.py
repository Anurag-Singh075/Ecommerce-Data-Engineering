
from sqlalchemy.orm import Session

from app.models.cart import Cart, CartItem


# Get customer's cart
def get_customer_cart(db: Session, customer_id: int):
    return db.query(Cart).filter(
        Cart.customer_id == customer_id
    ).first()


# Create a cart for customer
def create_cart(db: Session, customer_id: int):
    cart = Cart(customer_id=customer_id)

    db.add(cart)
    db.commit()
    db.refresh(cart)

    return cart



from app.models.product import Product


# Add product to customer's cart
def add_item_to_cart(
    db: Session,
    customer_id: int,
    product_id: int,
    quantity: int
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        return None

    if quantity <= 0 or product.stock_quantity < quantity:
        return None

    cart = get_customer_cart(db, customer_id)

    if cart is None:
        cart = create_cart(db, customer_id)

    existing_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id,
        CartItem.product_id == product_id
    ).first()

    if existing_item:
        if product.stock_quantity < existing_item.quantity + quantity:
            return None

        existing_item.quantity += quantity
    else:
        new_item = CartItem(
            cart_id=cart.id,
            product_id=product_id,
            quantity=quantity
        )

        db.add(new_item)

    db.commit()
    db.refresh(cart)

    return cart



# Update cart item quantity
def update_cart_item(
    db: Session,
    customer_id: int,
    product_id: int,
    quantity: int
):
    if quantity <= 0:
        return None

    cart = get_customer_cart(db, customer_id)

    if cart is None:
        return None

    cart_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id,
        CartItem.product_id == product_id
    ).first()

    if cart_item is None:
        return None

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None or product.stock_quantity < quantity:
        return None

    cart_item.quantity = quantity

    db.commit()
    db.refresh(cart)

    return cart

# Remove product from cart
def remove_cart_item(
    db: Session,
    customer_id: int,
    product_id: int
):
    cart = get_customer_cart(db, customer_id)

    if cart is None:
        return None

    cart_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id,
        CartItem.product_id == product_id
    ).first()

    if cart_item is None:
        return None

    db.delete(cart_item)
    db.commit()
    db.refresh(cart)

    return cart



# Get complete cart details
def get_cart_details(db: Session, customer_id: int):

    cart = get_customer_cart(db, customer_id)

    if cart is None:
        return {
            "items": [],
            "total_items": 0,
            "total_price": 0
        }

    items = []
    total_items = 0
    total_price = 0

    for cart_item in cart.items:
        product = cart_item.product

        subtotal = product.price * cart_item.quantity

        items.append({
            "product_id": product.id,
            "product_name": product.name,
            "price": product.price,
            "quantity": cart_item.quantity,
            "subtotal": subtotal
        })

        total_items += cart_item.quantity
        total_price += subtotal

    return {
        "items": items,
        "total_items": total_items,
        "total_price": total_price
    }

# Clear all products from customer's cart
def clear_customer_cart(db: Session, customer_id: int):

    cart = get_customer_cart(db, customer_id)

    if cart is None:
        return None

    for item in cart.items:
        db.delete(item)

    db.commit()
    db.refresh(cart)

    return {
        "message": "Cart cleared successfully",
        "customer_id": customer_id
    }
