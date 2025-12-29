from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Fungsi untuk inisialisasi database
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS participants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            city TEXT NOT NULL,
            country TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Route untuk halaman utama
@app.route('/')
def index():
    return render_template('index.html')

# Route untuk menambah data (form submission)
@app.route('/join', methods=['GET', 'POST'])
def join():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        city = request.form['city']
        country = request.form['country']
        phone = request.form['phone']
        
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO participants (name, email, city, country, phone)
            VALUES (?, ?, ?, ?, ?)
        ''', (name, email, city, country, phone))
        conn.commit()
        conn.close()
        
        return redirect(url_for('join'))
    
    return render_template('join.html')

# Route untuk melihat daftar participant
@app.route('/participants')
def participants():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT name, email, city, country, phone FROM participants')
    data = cursor.fetchall()
    conn.close()
    
    return render_template('participants.html', participants=data)

if __name__ == '__main__':
    init_db()  # Inisialisasi database saat aplikasi dijalankan
    app.run(debug=True, host='127.0.0.1', port=5000)