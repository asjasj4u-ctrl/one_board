import sqlite3

conn = sqlite3.connect("db.sqlite3")
cursor = conn.cursor()

# إنشاء جدول المنتجات
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    base_price REAL
)
""")

# إنشاء جدول المتاجر
cursor.execute("""
CREATE TABLE IF NOT EXISTS stores (
    id INTEGER PRIMARY KEY,
    name TEXT
)
""")

# إنشاء جدول الأسعار
cursor.execute("""
CREATE TABLE IF NOT EXISTS prices (
    id INTEGER PRIMARY KEY,
    product_id INTEGER,
    store_id INTEGER,
    price REAL,
    FOREIGN KEY(product_id) REFERENCES products(id),
    FOREIGN KEY(store_id) REFERENCES stores(id)
)
""")

conn.commit()
conn.close()
print("تم إنشاء قاعدة البيانات db.sqlite3 بنجاح.")
