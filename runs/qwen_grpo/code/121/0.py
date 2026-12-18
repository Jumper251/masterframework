import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('stocks.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY,
    stock_name TEXT NOT NULL,
    quantity INTEGER NOT NULL
)
''')

def buy_function(stock_name):
    # This function can be implemented to handle the logic of buying a stock
    print(f"Buying {stock_name}...")

def buy_stock():
    # Get stock name and quantity from the form
    stock_name = input("Enter stock name: ")
    quantity = int(input("Enter quantity: "))
    
    # Insert data into the database
    cursor.execute('INSERT INTO transactions (stock_name, quantity) VALUES (?, ?)', (stock_name, quantity))
    conn.commit()
    
    # Call the buy_function with the stock name
    buy_function(stock_name)

if __name__ == "__main__":
    buy_stock()
