import sqlite3, json

DB_FILE = "products.db"

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

cursor.execute("SELECT id, name, base_price, stores FROM products")
rows = cursor.fetchall()

products = []
for r in rows:
    stores = json.loads(r[3]) if r[3] else {}
    products.append({
        "id": r[0],
        "name": r[1],
        "base_price": r[2],
        "stores": stores
    })

with open("products.json", "w", encoding="utf-8") as f:
    json.dump(products, f, ensure_ascii=False, indent=2)

print("✅ تم تصدير البيانات إلى products.json بنجاح!")
conn.close()
