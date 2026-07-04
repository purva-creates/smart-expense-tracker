from flask import Flask, render_template, request, redirect
import sqlite3
from database import init_db
from categorizer import categorize_expense
app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('expenses.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    conn = get_db_connection()
    expenses = conn.execute('SELECT * FROM expenses ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('index.html', expenses=expenses)

@app.route('/add', methods=['POST'])
def add_expense():
    amount = request.form['amount']
    description = request.form['description']
    date = request.form['date']

    category = categorize_expense(description)

    conn = get_db_connection()
    conn.execute(
        'INSERT INTO expenses (amount, category, description, date) VALUES (?, ?, ?, ?)',
        (amount, category, description, date)
    )
    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/insights')
def insights():
    conn = get_db_connection()

    category_totals = conn.execute('''
        SELECT category, SUM(amount) as total
        FROM expenses
        GROUP BY category
        ORDER BY total DESC
    ''').fetchall()

    overall_total = conn.execute('SELECT SUM(amount) as total FROM expenses').fetchone()

    conn.close()

    return render_template('insights.html', category_totals=category_totals, overall_total=overall_total['total'])

if __name__ == '__main__':
    init_db()
    app.run(debug=True)