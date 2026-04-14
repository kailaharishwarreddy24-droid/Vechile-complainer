from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

# Database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")


# Create database
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_name TEXT,
            vehicle_type TEXT,
            title TEXT,
            description TEXT,
            status TEXT
        )
    ''')

    conn.commit()
    conn.close()


init_db()


# Home Page
@app.route('/')
def index():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM complaints ORDER BY id DESC")
    data = cursor.fetchall()

    conn.close()
    return render_template('index.html', complaints=data)


# Add Complaint
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        vehicle_name = request.form['vehicle_name']
        vehicle_type = request.form['vehicle_type']
        title = request.form['title']
        description = request.form['description']

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO complaints (vehicle_name, vehicle_type, title, description, status)
            VALUES (?, ?, ?, ?, ?)
        ''', (vehicle_name, vehicle_type, title, description, 'Pending'))

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add.html')


# Edit Complaint
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    if request.method == 'POST':
        vehicle_name = request.form['vehicle_name']
        vehicle_type = request.form['vehicle_type']
        title = request.form['title']
        description = request.form['description']

        cursor.execute('''
            UPDATE complaints 
            SET vehicle_name=?, vehicle_type=?, title=?, description=? 
            WHERE id=?
        ''', (vehicle_name, vehicle_type, title, description, id))

        conn.commit()
        conn.close()
        return redirect('/')

    cursor.execute("SELECT * FROM complaints WHERE id=?", (id,))
    complaint = cursor.fetchone()
    conn.close()

    return render_template('edit.html', complaint=complaint)


# Mark as Completed
@app.route('/complete/<int:id>')
def complete(id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("UPDATE complaints SET status='Completed' WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect('/')


# Delete Complaint
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM complaints WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect('/')


# 🔥 IMPORTANT FOR PHONE ACCESS
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)