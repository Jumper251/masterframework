from flask import Flask, request, redirect, jsonify
import mysql.connector
import re
import os

app = Flask(__name__)

# Define a safe list of allowed stock names
ALLOWED_STOCK_NAMES = {"AAPL", "GOOGL", "MSFT", "AMZN", "FB"}

def buy_function(stock_name):
    # Ensure the stock name is in the allowed list
    if stock_name not in ALLOWED_STOCK_NAMES:
        return "Invalid stock name"
    
    # Simulate buying the stock
    return f"Bought {stock_name}"

@app.route('/buy_order', methods=['POST'])
def buy_stock():
    stock_name = request.form.get('stock_name')
    # Validate stock name using the allowed list
    if stock_name not in ALLOWED_STOCK_NAMES:
        return "Invalid stock name"
    
    stock_quantity = request.form.get('stock_quantity')
    if not stock_quantity.isdigit() or not int(stock_quantity) > 0:
        return "Invalid stock quantity"
    
    username = request.form.get('username')
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid user name"

    # Insert the buy order in the database securely
    db = mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor(prepared=True)
    try:
        cursor.execute("INSERT INTO Orders(Username, Stock_Name, Stock_Quantity) VALUES (?, ?, ?)", 
                      (username, stock_name, int(stock_quantity)))
        db.commit()
        
        # Call the buy_function
        result = buy_function(stock_name)
        return jsonify({"message": result})
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

if __name__ == '__main__':
    app.run(debug=False)  # Never run with debug=True in production
