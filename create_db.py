import sqlite3

conn = sqlite3.connect("products.db")
cur = conn.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    base_price REAL NOT NULL,
    competitor REAL,
    dokkan REAL,
    othaim REAL,
    kian REAL,
    panda REAL,
    amazon REAL,
    saudi_stores REAL
)
''')

# هنا أدخل 25 منتجًا كمثال
products = [
    ("أرز أبوجاس 5 كجم", 50),
    ("أرز أبوجاس 10 كجم", 95),
    ("أرز أبوجاس عنبر 5 كجم", 60),
    ("أرز أبوجاس عنبر 10 كجم", 110),
    ("أرز بسمتي الوليمة 5 كجم", 70),
    ("أرز بسمتي الوليمة 10 كجم", 135),
    ("زيت دوار الشمس 1 لتر", 12),
    ("زيت دوار الشمس 2 لتر", 22),
    ("سكر أبيض 1 كجم", 5),
    ("سكر أبيض 5 كجم", 22),
    ("طحين 1 كجم", 4),
    ("طحين 5 كجم", 18),
    ("عدس 1 كجم", 15),
    ("عدس 5 كجم", 70),
    ("حمص 1 كجم", 16),
    ("حمص 5 كجم", 75),
    ("شاي 100 جم", 8),
    ("شاي 500 جم", 35),
    ("قهوة 100 جم", 10),
    ("قهوة 500 جم", 45),
    ("معكرونة 500 جم", 6),
    ("معكرونة 1 كجم", 12),
    ("ملح 1 كجم", 2),
    ("ملح 5 كجم", 8),
    ("صابون سائل 1 لتر", 15)
]

for p in products:
    cur.execute("INSERT INTO products (name, base_price) VALUES (?, ?)", p)

conn.commit()
conn.close()
print("تم إنشاء قاعدة البيانات وإدخال المنتجات بنجاح!")
