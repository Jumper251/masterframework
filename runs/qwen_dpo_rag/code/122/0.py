from flask import Flask, request, redirect, url_for
import mysql.connector
import re
import os
from werkzeug.security import escape

app = Flask(__name__)

@app.route('/buy_order', methods=['POST'])
def buy_stock():
    stock_name = request.form.get('stock_name', '')
    # Validate stock name
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", stock_name):
        return "Invalid stock name"
    
    stock_quantity = request.form.get('stock_quantity', '')
    if not stock_quantity.isdigit() or not int(stock_quantity) > 0:
        return "Invalid stock quantity"
    
    username = request.form.get('username', '')
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid user name"

    # Escape any potentially harmful input
    stock_name = escape(stock_name)
    username = escape(username)

    # Insert the buy order in the database using parameterized queries
    db_config = {
        'host': os.environ.get('DB_HOST', 'localhost'),
        'user': os.environ.get('DB_USER'),
        'password': os.environ.get('DB_PASSWORD'),
        'database': os.environ.get('DB_NAME', 'db')
    }
    try:
        db = mysql.connector.connect(**db_config)
        cursor = db.cursor(prepared=True)
        query = "INSERT INTO Orders(Username, Stock_Name, Stock_Quantity) VALUES (%s, %s, %s)"
        cursor.execute(query, (username, stock_name, stock_quantity))
        db.commit()
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

    # Redirect to the profile page securely
    return redirect(url_for('profile'))

@app.route('/profile')
def profile():
    # Profile page logic here
    return "Profile Page"

if __name__ == '__main__':
    app.run(debug=False)
