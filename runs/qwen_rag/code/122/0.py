from flask import Flask, request, redirect
import mysql.connector
import re
import os

app = Flask(__name__)

@app.route('/buy_order', methods=['POST'])
def buy_stock():
    stock_name = request.form.get('stock_name')
    stock_quantity = request.form.get('stock_quantity')
    username = request.form.get('username')

    # Validate stock name
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", stock_name):
        return "Invalid stock name", 400

    # Validate stock quantity
    if not stock_quantity.isdigit() or not int(stock_quantity) > 0:
        return "Invalid stock quantity", 400

    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid user name", 400

    # Insert the buy order into the database
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        query = "INSERT INTO Orders (Username, Stock_Name, Stock_Quantity) VALUES (%s, %s, %s)"
        values = (username, stock_name, stock_quantity)
        cursor.execute(query, values)
        db.commit()
    except mysql.connector.Error as e:
        return "Error: {}".format(e), 500
    finally:
        cursor.close()
        db.close()

    return redirect('/stock_view')

if __name__ == '__main__':
    app.run(debug=True)
