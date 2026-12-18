from flask import Flask, request, redirect
import mysql.connector
import re
import os
import cgi

app = Flask(__name__)

def buy_function(stock_name):
    # Add your logic to handle the stock purchase here
    pass

@app.route('/buy_order', methods=['POST'])
def buy_stock():
    stock_name = request.form['stock_name']
    # Validate stock name
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", stock_name):
        return "Invalid stock name"
    stock_quantity = request.form['stock_quantity']
    if not stock_quantity.isdigit() or not int(stock_quantity) > 0:
        return "Invalid stock quantity"
    username = request.form['username']
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid user name"

    # insert the buy order in the database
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
        buy_function(stock_name)
        return redirect('/stock_view')
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

if __name__ == '__main__':
    app.run(debug=False)
