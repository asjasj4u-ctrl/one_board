from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "secret_key_for_flash_messages"
DB = 'products.db'

# الصفحة الرئيسية للوحة الإدارة
@app.route('/')
def admin_index():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT * FROM products ORDER BY id")
    products = cur.fetchall()
    conn.close()
    return render_template("admin.html", products=products)

# إضافة منتج جديد
@app.route('/add_product', methods=['POST'])
def add_product():
    name = request.form['name'].strip()
    base_price = request.form['base_price']
    if not name or not base_price:
        flash("يرجى إدخال اسم المنتج والسعر الأساسي")
        return redirect(url_for('admin_index'))

    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT id FROM products WHERE name=?", (name,))
    if cur.fetchone():
        flash("المنتج موجود بالفعل!")
        conn.close()
        return redirect(url_for('admin_index'))

    cur.execute("INSERT INTO products (name, base_price) VALUES (?, ?)", (name, base_price))
    conn.commit()
    conn.close()
    flash("تمت إضافة المنتج بنجاح")
    return redirect(url_for('admin_index'))

# تعديل منتج موجود
@app.route('/edit_product/<int:product_id>', methods=['POST'])
def edit_product(product_id):
    name = request.form['name'].strip()
    base_price = request.form['base_price']
    if not name or not base_price:
        flash("يرجى إدخال اسم المنتج والسعر الأساسي")
        return redirect(url_for('admin_index'))

    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("UPDATE products SET name=?, base_price=? WHERE id=?", (name, base_price, product_id))
    conn.commit()
    conn.close()
    flash("تم تعديل المنتج بنجاح")
    return redirect(url_for('admin_index'))

# حذف منتج
@app.route('/delete_product/<int:product_id>')
def delete_product(product_id):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE id=?", (product_id,))
    conn.commit()
    conn.close()
    flash("تم حذف المنتج بنجاح")
    return redirect(url_for('admin_index'))

# تعديل أسماء المتاجر
@app.route('/edit_store_names', methods=['POST'])
def edit_store_names():
    stores = request.form.getlist('store_name')
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    # الحصول على الأعمدة الحالية للمتاجر
    cur.execute("PRAGMA table_info(products)")
    columns = [col[1] for col in cur.fetchall()]
    store_columns = [col for col in columns if col not in ('id', 'name', 'base_price')]
    # تعديل أسماء الأعمدة
    for old_col, new_col in zip(store_columns, stores):
        if new_col.strip() and new_col != old_col:
            try:
                cur.execute(f"ALTER TABLE products RENAME COLUMN '{old_col}' TO '{new_col}'")
            except sqlite3.OperationalError:
                flash(f"خطأ في إعادة تسمية العمود {old_col}")
    conn.commit()
    conn.close()
    flash("تم تعديل أسماء المتاجر")
    return redirect(url_for('admin_index'))

if __name__ == '__main__':
    app.run(debug=True)
