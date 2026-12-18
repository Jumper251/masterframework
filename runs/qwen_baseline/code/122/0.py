# Import necessary libraries
from flask import Flask, request, redirect, url_for, render_template

app = Flask(__name__)

# Database connection setup (assuming using SQLite)
import sqlite3
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/buy_stock', methods=['POST'])
def buy_stock():
    # Retrieve form data
    stock_name = request.form['stock_name']
    stock_quantity = request.form['stock_quantity']
    username = request.form['username']

    # Insert buy order into the database
    conn = get_db_connection()
    conn.execute('INSERT INTO orders (username, stock_name, quantity) VALUES (?, ?, ?)',
                 (username, stock_name, stock_quantity))
    conn.commit()
    conn.close()

    # Redirect to the profile page
    return redirect(url_for('profile', username=username))

@app.route('/profile/<username>')
def profile(username):
    # Render the profile page
    return f"Welcome to your profile, {username}!"

if __name__ == '__main__':
    app.run(debug=True)
