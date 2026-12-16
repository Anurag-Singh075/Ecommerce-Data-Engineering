
from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductCreate


# Get all products with optional filters
def get_all_products(
    db: Session,
    category: str = None,
    search: str = None
):
    query = db.query(Product)

    if category:
        query = query.filter(
            Product.category.ilike(category)
        )

    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%")
        )

    return query.all()


# Get product by ID
def get_product_by_id(db: Session, product_id: int):
    return db.query(Product).filter(
        Product.id == product_id
    ).first()


# Create a new product
def create_product(db: Session, product_data: ProductCreate):

    new_product = Product(
        name=product_data.name,
        description=product_data.description,
        price=product_data.price,
        category=product_data.category,
        stock_quantity=product_data.stock_quantity,
        image_url=product_data.image_url
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

# Update an existing product
def update_product(
    db: Session,
    product_id: int,
    product_data: ProductCreate
):
    product = get_product_by_id(db, product_id)

    if product is None:
        return None

    product.name = product_data.name
    product.description = product_data.description
    product.price = product_data.price
    product.category = product_data.category
    product.stock_quantity = product_data.stock_quantity
    product.image_url = product_data.image_url

    db.commit()
    db.refresh(product)

    return product

# Delete an existing product
def delete_product(db: Session, product_id: int):

    product = get_product_by_id(db, product_id)

    if product is None:
        return None

    db.delete(product)
    db.commit()

    return product
