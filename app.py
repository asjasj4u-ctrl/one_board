from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)
DB = 'products.db'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_products')
def get_products():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute('''
        SELECT id, name, base_price, competitor, dokkan, othaim, kian, panda, amazon, saudi_stores
        FROM products
        ORDER BY id
    ''')
    rows = cur.fetchall()
    conn.close()

    products = []
    for r in rows:
        stores = [r[3] or "", r[4] or "", r[5] or "", r[6] or "", r[7] or "", r[8] or "", r[9] or ""]
        products.append({"id": r[0], "name": r[1], "base": r[2], "stores": stores})

    return jsonify(products)

@app.route('/save_prices', methods=['POST'])
def save_prices():
    data = request.json
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    for item in data:
        store_values = item["stores"]
        cur.execute('''
            UPDATE products SET
            competitor=?, dokkan=?, othaim=?, kian=?, panda=?, amazon=?, saudi_stores=?
            WHERE id=?
        ''', (*store_values, item["id"]))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "تم الحفظ في قاعدة البيانات بنجاح!"})

if __name__ == '__main__':
    app.run(debug=True)
