

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Register database models
from app import models

# Import API routers
from app.routers.products import router as products_router
from app.routers.cart import router as cart_router
from app.routers.customers import router as customers_router
from app.routers.orders import router as orders_router
from app.routers.payments import router as payments_router


app = FastAPI(
    title="E-Commerce API",
    description="Backend API for our E-Commerce Application",
    version="1.0.0"
)


# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register all routers
app.include_router(products_router)
app.include_router(cart_router)
app.include_router(customers_router)
app.include_router(orders_router)
app.include_router(payments_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to E-Commerce API",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }












# from fastapi import APIRouter, HTTPException, Query

# router = APIRouter(
#     prefix="/products",
#     tags=["Products"]
# )

# products = [
#     {
#         "id": 1,
#         "name": "Wireless Headphones",
#         "price": 2499,
#         "category": "Electronics",
#         "description": "High quality wireless headphones"
#     },
#     {
#         "id": 2,
#         "name": "Smart Watch",
#         "price": 3999,
#         "category": "Electronics",
#         "description": "Smart watch with fitness tracking"
#     },
#     {
#         "id": 3,
#         "name": "Men's T-Shirt",
#         "price": 799,
#         "category": "Fashion",
#         "description": "Comfortable cotton t-shirt"
#     },
#     {
#         "id": 4,
#         "name": "Coffee Maker",
#         "price": 1999,
#         "category": "Home",
#         "description": "Automatic coffee maker"
#     }
# ]


# # Get all products with optional category and search filters
# @router.get("/")
# def get_products(
#     category: str = None,
#     search: str = None
# ):
#     result = products

#     if category:
#         result = [
#             product for product in result
#             if product["category"].lower() == category.lower()
#         ]

#     if search:
#         result = [
#             product for product in result
#             if search.lower() in product["name"].lower()
#         ]

#     return result


# # Get a single product by ID
# @router.get("/{product_id}")
# def get_product(product_id: int):
#     for product in products:
#         if product["id"] == product_id:
#             return product

#     raise HTTPException(
#         status_code=404,
#         detail="Product not found"
#     )


