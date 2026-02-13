import sqlite3

DB = 'products.db'

# قائمة المنتجات (مثال: أضف المنتجات الـ60 الحقيقية هنا)
products_data = [
    # ("اسم المنتج", السعر الأساسي)
    ("منتج 1", 100),
    ("منتج 2", 200),
    ("منتج 3", 150),
    ("منتج 4", 250),
    # ... أكمل جميع المنتجات حتى 60
]

# التأكد من وجود الجدول، وإنشاؤه إذا لم يكن موجودًا
conn = sqlite3.connect(DB)
cur = conn.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    base_price REAL NOT NULL,
    competitor TEXT,
    dokkan TEXT,
    othaim TEXT,
    kian TEXT,
    panda TEXT,
    amazon TEXT,
    saudi_stores TEXT
)
''')

# مسح البيانات القديمة (اختياري إذا تريد استبدالها)
cur.execute('DELETE FROM products')

# إضافة المنتجات
for name, price in products_data:
    cur.execute('''
        INSERT INTO products (name, base_price, competitor, dokkan, othaim, kian, panda, amazon, saudi_stores)
        VALUES (?, ?, "", "", "", "", "", "", "")
    ''', (name, price))

conn.commit()
conn.close()
print("✅ تم تعبئة قاعدة البيانات بالنسخة المستقرة 101 بنجاح!")
