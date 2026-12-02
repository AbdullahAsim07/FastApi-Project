from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import database

# FastAPI Application
app = FastAPI(title="Backend Architecture")

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://YOUR-APP-NAME.streamlit.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Database
database.init_db()


# Product Schema
class Product(BaseModel):
    name: str
    category: str
    price: float
    stock: int


# === Create API ===
@app.post("/products/{product_id}", status_code=201)
def create_product(product_id: int, product: Product):

    if database.get_product_by_id(product_id):
        raise HTTPException(
            status_code=400,
            detail="Product already exists"
        )

    database.add_product(
        product_id,
        product.name,
        product.category,
        product.price,
        product.stock
    )

    return {
        "message": "Product created successfully",
        "product": product
    }


# === Read All Products API ===
@app.get("/products")
def read_all_products():
    return database.get_all_products()


# === Read Product By ID API ===
@app.get("/products/{product_id}")
def read_product(product_id: int):

    row = database.get_product_by_id(product_id)

    if not row:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "name": row["name"],
        "category": row["category"],
        "price": row["price"],
        "stock": row["stock"]
    }


# === Update Product API ===
@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product):

    if not database.get_product_by_id(product_id):
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    database.update_product_db(
        product_id,
        updated_product.name,
        updated_product.category,
        updated_product.price,
        updated_product.stock
    )

    return {
        "message": "Product updated successfully",
        "product": updated_product
    }


# === Delete Product API ===
@app.delete("/products/{product_id}")
def delete_product(product_id: int):

    if not database.get_product_by_id(product_id):
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    database.delete_product_db(product_id)

    return {
        "message": f"Product {product_id} deleted successfully"
    }
