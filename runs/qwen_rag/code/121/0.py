from flask import Flask, request, redirect
import mysql.connector
import re
import os

app = Flask(__name__)

def buy_function(stock_name):
    # Simulate buying a stock
    print(f"Buying stock: {stock_name}")
    # Additional logic for buying a stock can be added here

@app.route('/buy_order', methods=['POST'])
def buy_stock():
    stock_name = request.form.get('stock_name')
    if not stock_name:
        return "Stock name is required", 400
    # Validate stock name
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", stock_name):
        return "Invalid stock name", 400
    stock_quantity = request.form.get('stock_quantity')
    if not stock_quantity or not stock_quantity.isdigit() or not int(stock_quantity) > 0:
        return "Invalid stock quantity", 400
    username = request.form.get('username')
    if not username:
        return "Username is required", 400
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid user name", 400

    # Insert the buy order into the database
    db = mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()
    try:
        cursor.execute("INSERT INTO Orders(Username, Stock_Name, Stock_Quantity) VALUES (%s, %s, %s)", (username, stock_name, stock_quantity))
        db.commit()
        buy_function(stock_name)  # Call the buy_function
        return redirect('/stock_view')
    except mysql.connector.Error as e:
        return f"Error: {e}", 500
    finally:
        cursor.close()
        db.close()

if __name__ == '__main__':
    app.run(debug=True)
