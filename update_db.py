import sqlite3
import pandas as pd
import os

DB = 'products.db'
EXCEL_FILE = 'products.xlsx'
store_columns = ["competitor", "dokkan", "othaim", "kian", "panda", "amazon", "saudi_stores"]

if not os.path.exists(EXCEL_FILE):
    raise FileNotFoundError(f"ملف Excel غير موجود: {EXCEL_FILE}")

conn = sqlite3.connect(DB)
cur = conn.cursor()

for col in store_columns:
    try:
        cur.execute(f"ALTER TABLE products ADD COLUMN {col} REAL")
        print(f"تمت إضافة العمود: {col}")
    except sqlite3.OperationalError:
        print(f"العمود موجود بالفعل: {col}")

df = pd.read_excel(EXCEL_FILE, usecols=[0, 1])

for idx, row in df.iterrows():
    name = row[0]
    base_price = row[1]
    cur.execute("SELECT id FROM products WHERE name=?", (name,))
    if cur.fetchone() is None:
        cur.execute('INSERT INTO products (name, base_price) VALUES (?, ?)', (name, base_price))
        print(f"تم إضافة المنتج: {name}")

conn.commit()
conn.close()
print("✅ تم تحديث قاعدة البيانات بنجاح! الجدول جاهز للعرض.")
