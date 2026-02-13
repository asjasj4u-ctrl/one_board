import sqlite3

conn = sqlite3.connect("prices.db")
c = conn.cursor()

# جدول المنتجات
c.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    base_price REAL
)
""")

# جدول المتاجر
c.execute("""
CREATE TABLE IF NOT EXISTS stores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
)
""")

# جدول الرسائل التسويقية
c.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT
)
""")

# جدول حفظ اللوحات (الأسعار اليومية)
c.execute("""
CREATE TABLE IF NOT EXISTS boards (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT,
    created_at TEXT
)
""")

conn.commit()
conn.close()
print("✅ قاعدة البيانات جاهزة تمامًا")
