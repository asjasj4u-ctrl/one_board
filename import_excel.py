import pandas as pd
import sqlite3

DB_FILE = "db.sqlite3"
EXCEL_FILE = "Products.xlsx"  # ملف Excel

# قراءة البيانات من Excel
df = pd.read_excel(EXCEL_FILE)  # الأعمدة: Product, BasePrice, Store1..Store7

# ربط قاعدة البيانات
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

# مسح البيانات القديمة
cursor.execute("DELETE FROM products;")
cursor.execute("DELETE FROM stores;")
cursor.execute("DELETE FROM prices;")  # نتركها فارغة

# إدخال المنتجات
for idx, row in df.iterrows():
    cursor.execute(
        "INSERT INTO products (id, name, base_price) VALUES (?, ?, ?);",
        (idx+1, row['Product'], row['BasePrice'])
    )

# إدخال المتاجر السبعة (من أول صف فقط)
store_names = [row for row in df.columns if row.startswith('Store')]
for idx, store_col in enumerate(store_names):
    cursor.execute(
        "INSERT INTO stores (id, name) VALUES (?, ?);",
        (idx+1, df[store_col][0])  # اسم المتجر من أول صف
    )

conn.commit()
conn.close()
print("تم تحديث قاعدة البيانات بالمنتجات والمتاجر. جدول الأسعار فارغ للتعبئة لاحقًا.")
