from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = "mLAC_Project_2026"

def init_db():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS books 
                      (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, author TEXT, 
                       status TEXT, issued_to TEXT, return_date TEXT)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS members 
                      (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT, password TEXT)''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name, email, password = request.form['name'], request.form['email'], request.form['password']
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO members (name, email, password) VALUES (?, ?, ?)", (name, email, password))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('signup.html')

@app.route('/login', methods=['POST'])
def login():
    username, password = request.form['username'], request.form['password']
    if username == "admin" and password == "password":
        session['user'], session['role'] = "Admin", "admin"
        return redirect(url_for('admin_dashboard'))
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM members WHERE name=? AND password=?", (username, password))
    member = cursor.fetchone()
    conn.close()
    if member:
        session['user'], session['role'] = member[1], "customer"
        return redirect(url_for('customer_available'))
    return "Invalid Credentials"

@app.route('/admin_dashboard')
def admin_dashboard():
    if session.get('role') != 'admin': return redirect(url_for('index'))
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    conn.close()
    return render_template('dashboard.html', books=books, page_title="All Library Books")

@app.route('/admin/available')
def admin_available():
    if session.get('role') != 'admin': return redirect(url_for('index'))
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books WHERE status='Available'")
    books = cursor.fetchall()
    conn.close()
    return render_template('dashboard.html', books=books, page_title="Available Books Inventory")

@app.route('/admin/issued')
def admin_issued():
    if session.get('role') != 'admin': return redirect(url_for('index'))
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books WHERE status='Issued'")
    books = cursor.fetchall()
    conn.close()
    return render_template('dashboard.html', books=books, page_title="Issued Books Report")

@app.route('/customer/available')
def customer_available():
    if session.get('role') != 'customer': return redirect(url_for('index'))
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books WHERE status='Available'")
    books = cursor.fetchall()
    conn.close()
    return render_template('customer_portal.html', books=books, view="available")

@app.route('/customer/history')
def customer_history():
    if session.get('role') != 'customer': return redirect(url_for('index'))
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books WHERE issued_to=?", (session['user'],))
    books = cursor.fetchall()
    conn.close()
    return render_template('customer_portal.html', books=books, view="history")

@app.route('/add_book', methods=['POST'])
def add_book():
    title, author = request.form['title'], request.form['author']
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO books (title, author, status) VALUES (?, ?, 'Available')", (title, author))
    conn.commit()
    conn.close()
    return redirect(url_for('admin_dashboard'))

@app.route('/issue_book/<int:book_id>', methods=['POST'])
def issue_book(book_id):
    member_name = request.form['member_name']
    ret_date = (datetime.now() + timedelta(days=30)).strftime('%Y-%m-%d')
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE books SET status='Issued', issued_to=?, return_date=? WHERE id=?", (member_name, ret_date, book_id))
    conn.commit()
    conn.close()
    return redirect(url_for('admin_dashboard'))

@app.route('/return_book/<int:book_id>')
def return_book(book_id):
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE books SET status='Available', issued_to=NULL, return_date=NULL WHERE id=?", (book_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('admin_dashboard'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)