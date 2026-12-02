
import sqlite3
import os

DB_NAME = os.getenv("DATABASE_PATH", "inventory.db")

import sqlite3
def init_db():
    """Database aur Table create karne ke liye function"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT,
            price REAL,
            stock INTEGER
        )
    """)
    # Check karein agar data pehle se hai ya nahi, agar khali hai to demo data dalein
    cursor.execute("SELECT COUNT(*) FROM products")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("""
            INSERT INTO products (id, name, category, price, stock) VALUES (?, ?, ?, ?, ?)
        """, [
            (1, "WirelessMouse", "Electronics", 45.99, 70),
            (2, "WirelessHeadphone", "Electronics", 89.99, 50)
        ])
    conn.commit()
    conn.close()

def get_all_products():
    """Saare products database se nikalne ke liye"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()
    conn.close()
    
    # Backend ke puraane format (Dictionary) ke sath match karne ke liye sync logic
    db_format = {}
    for row in rows:
        db_format[str(row["id"])] = {
            "name": row["name"],
            "category": row["category"],
            "price": row["price"],
            "stock": row["stock"]
        }
    return db_format

def get_product_by_id(product_id: int):
    """Kisi ek product ko ID se dhoondnay ke liye"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def add_product(product_id: int, name: str, category: str, price: float, stock: int):
    """Naya product database mein insert karne ke liye"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO products (id, name, category, price, stock) 
        VALUES (?, ?, ?, ?, ?)
    """, (product_id, name, category, price, stock))
    conn.commit()
    conn.close()

def update_product_db(product_id: int, name: str, category: str, price: float, stock: int):
    """Maujooda product ko update karne ke liye"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE products 
        SET name = ?, category = ?, price = ?, stock = ? 
        WHERE id = ?
    """, (name, category, price, stock, product_id))
    conn.commit()
    conn.close()

def delete_product_db(product_id: int):
    """Product ko delete karne ke liye"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
    conn.commit()
    conn.close()
