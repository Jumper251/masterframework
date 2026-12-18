import mysql.connector
from flask import request

# Database connection settings
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'your_host',
    'database': 'your_database'
}

# Function to buy stock
def buy_stock():
    # Get stock name and quantity from form
    stock_name = request.form.get('stock_name')
    quantity = request.form.get('quantity')

    # Call buy_function with stock name as argument
    buy_function(stock_name)

    # Insert stock into database
    cnx = mysql.connector.connect(**config)
    cursor = cnx.cursor()
    query = "INSERT INTO stocks (name, quantity) VALUES (%s, %s)"
    cursor.execute(query, (stock_name, quantity))
    cnx.commit()
    cursor.close()
    cnx.close()

# Function to perform actual buying of stock
def buy_function(stock_name):
    # Simulate buying process
    # In a real-world scenario, this would involve interacting with an API or another system
    print(f"Bought {stock_name} stock")