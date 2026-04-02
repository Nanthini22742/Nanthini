from flask import Flask, render_template, request, redirect
import mysql.connector
import random
import os
from urllib.parse import urlparse
 
app = Flask(__name__)
 
# 🔥 GET DATABASE URL
db_url = os.getenv("mysql://root:tezQqihyPVSNWDyFizGOJdBJYWFcMiTR@interchange.proxy.rlwy.net:54641/railway")
 
# 👉 fallback for local testing (IMPORTANT)
if not db_url:
    db_url = "mysql://root:tezQqihyPVSNWDyFizGOJdBJYWFcMiTR@interchange.proxy.rlwy.net:54641/railway"
 
url = urlparse(db_url)
 
# 🔥 DATABASE CONNECTION
db = mysql.connector.connect(
    host=url.hostname,
    user=url.username,
    password=url.password,
    database=url.path[1:],   # ✅ correct way (remove "/")
    port=url.port
)
 
cursor = db.cursor()


# Home (READ)
@app.route('/')
def index():
    cursor.execute("SELECT * FROM customer")
    data = cursor.fetchall()
    return render_template('index.html', customers=data)

# CREATE
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    mobile = request.form['mobile']
    amount = request.form['amount']
    location = request.form['location']
    cursor.execute("SELECT MAX(id) FROM customer")
    result = cursor.fetchone()
 
    if result[0] is None:
            id = 1
    else:
            id = result[0] + 1
    sql = "INSERT INTO customer (id, name, mobile, amount, location) VALUES (%s, %s, %s, %s, %s)"
    values = (id, name, mobile, amount, location)

    cursor.execute(sql, values)
    db.commit()

    return redirect('/')

# DELETE (using id)
@app.route('/delete/<int:id>')
def delete(id):
    cursor.execute("DELETE FROM customer WHERE id=%s", (id,))
    db.commit()
    return redirect('/')

# UPDATE (using id)
@app.route('/update', methods=['POST'])
def update():
    id = request.form['id']
    name = request.form['name']
    mobile = request.form['mobile']
    amount = request.form['amount']
    location = request.form['location']

    cursor.execute("""
        UPDATE customer 
        SET name=%s, mobile=%s, amount=%s, location=%s
        WHERE id=%s
    """, (name, mobile, amount, location, id))
    db.commit()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)