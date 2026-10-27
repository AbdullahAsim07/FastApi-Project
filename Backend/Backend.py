from fastapi import FastAPI, HTTPException
# yeh pydantic ka use hu ahai 
from pydantic import BaseModel
# Hum ne apni nayi database file se functions import kar liye
import database

# fastapi ko hum app ma band kare ga
app = FastAPI(title="Backend Architecture")

# Server start hote hi database initialize ho jaye ga
database.init_db()

# ab hum Product ka BaseModel bataye ga mager yeh schmea hai bas name change hai
class Product(BaseModel):
   name: str
   category: str
   price: float
   stock: int

# ===Create Api ====
@app.post("/products/{product_id}", status_code=201)
def create_product(product_id: int, product: Product):
# ager product db ma hogi toh
   if database.get_product_by_id(product_id):
      raise HTTPException(status_code=400, detail="Product already exists")
# ager product nhi mile toh 
   database.add_product(product_id, product.name, product.category, product.price, product.stock)
   return {"message": "Product created successfully", "product": product}

# === Read  Api  (all) ====
@app.get("/products")
def read_all_products():
   # database file se saara data return kare ga
   return database.get_all_products()

#  ===Read Api (by id )===
@app.get("/products/{product_id}")
def read_product(product_id: int):
   row = database.get_product_by_id(product_id)
   # ager productid db ma nhi hai toh wo
   if not row:
      raise HTTPException(status_code=404, detail="Product not found")
   # toh wo database ma sa product ki id return kar dega
   return {
       "name": row["name"],
       "category": row["category"],
       "price": row["price"],
       "stock": row["stock"]
   }

# ====Update Api====
@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product):
   # ager product nhi mile toh yeh messgae bheje ga
   if not database.get_product_by_id(product_id):
      raise HTTPException(status_code=404, detail="Product not found")
   # ager mil gayi toh
   database.update_product_db(product_id, updated_product.name, updated_product.category, updated_product.price, updated_product.stock)
   return {"message": "Product updated successfully", "product": updated_product}

# === Delete Product===
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
   if not database.get_product_by_id(product_id):
      raise HTTPException(status_code=404, detail="Product not found")
   # ager us ko mil gayi toh wo usko database se remove kar dega
   database.delete_product_db(product_id)
   return {"message": f"Product {product_id} deleted successfully"}
