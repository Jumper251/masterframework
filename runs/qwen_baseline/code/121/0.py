import sqlite3

def buy_stock(stock_name, quantity):
    # Insert the stock purchase into the database
    conn = sqlite3.connect('stock_database.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO purchases (stock_name, quantity) VALUES (?, ?)", (stock_name, quantity))
    conn.commit()
    conn.close()
    
    # Call the buy_function
    buy_function(stock_name)

def buy_function(stock_name):
    # Implement the logic for the buy_function
    print(f"Stock {stock_name} has been bought.")

# Example usage
buy_stock("AAPL", 10)
