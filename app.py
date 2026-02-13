from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)
DATABASE = 'db.sqlite3'

# ==================== وظائف قاعدة البيانات ====================
def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def get_products():
    conn = get_connection()
    products = conn.execute("SELECT id, name, base_price FROM products ORDER BY id").fetchall()
    conn.close()
    return products

def get_stores():
    conn = get_connection()
    stores = conn.execute("SELECT id, name FROM stores ORDER BY id").fetchall()
    conn.close()
    return stores

@app.route('/')
def index():
    products = get_products()
    stores = get_stores()
    return render_template('index.html', products=products, stores=stores)

@app.route('/update_price', methods=['POST'])
def update_price():
    data = request.get_json()
    product_id = data.get('product_id')
    store_id = data.get('store_id')
    price = data.get('price')
    conn = get_connection()
    conn.execute("INSERT OR REPLACE INTO prices (product_id, store_id, price) VALUES (?, ?, ?)",
                 (product_id, store_id, price))
    conn.commit()
    conn.close()
    return jsonify({'status':'success'})

@app.route('/admin_action', methods=['POST'])
def admin_action():
    data = request.get_json()
    action = data.get('action')
    conn = get_connection()
    if action == 'add_store':
        name = data.get('name')
        conn.execute("INSERT INTO stores (name) VALUES (?)", (name,))
    elif action == 'edit_store':
        store_id = data.get('store_id')
        new_name = data.get('name')
        conn.execute("UPDATE stores SET name=? WHERE id=?", (new_name, store_id))
    elif action == 'delete_store':
        store_id = data.get('store_id')
        conn.execute("DELETE FROM stores WHERE id=?", (store_id,))
    elif action == 'add_product':
        name = data.get('name')
        base_price = data.get('base_price')
        conn.execute("INSERT INTO products (name, base_price) VALUES (?, ?)", (name, base_price))
    elif action == 'edit_product':
        product_id = data.get('product_id')
        new_name = data.get('name')
        new_price = data.get('base_price')
        conn.execute("UPDATE products SET name=?, base_price=? WHERE id=?", (new_name, new_price, product_id))
    elif action == 'delete_product':
        product_id = data.get('product_id')
        conn.execute("DELETE FROM products WHERE id=?", (product_id,))
    conn.commit()
    conn.close()
    return jsonify({'status':'success'})

if __name__ == '__main__':
    app.run(debug=True)
