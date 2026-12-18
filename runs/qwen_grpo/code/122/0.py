import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('stocks.db')
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL,
    stock_name TEXT NOT NULL,
    stock_quantity INTEGER NOT NULL
)
''')

# Get input from user
stock_name = input("Enter the stock name: ")
stock_quantity = int(input("Enter the quantity: "))
username = input("Enter your username: ")

# Insert data into the database
cursor.execute('''
INSERT INTO orders (username, stock_name, stock_quantity) VALUES (?, ?, ?)
''', (username, stock_name, stock_quantity))

# Commit changes and close the connection
conn.commit()
conn.close()

print("Order placed successfully. Redirecting to profile page...")
