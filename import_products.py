import pandas as pd
import sqlite3

DB_FILE = "db.sqlite3"
EXCEL_FILE = "Products.xlsx"  # تأكد أن اسم الملف مطابق

# قراءة البيانات من Excel
df = pd.read_excel(EXCEL_FILE)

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
        (idx+1, row['المنتج'], row['السعر_الأساسي'])
    )

# إدخال المتاجر (أسماء الأعمدة من العمود 3 إلى العمود الأخير)
store_columns = df.columns[2:]  # ['الدكان', 'كيان', 'المنافس', 'العثيم', 'امازون']
for idx, store_col in enumerate(store_columns):
    cursor.execute(
        "INSERT INTO stores (id, name) VALUES (?, ?);",
        (idx+1, store_col)
    )

conn.commit()
conn.close()
print("تم تحديث قاعدة البيانات بالمنتجات والمتاجر. جدول الأسعار فارغ للتعبئة لاحقًا.")
