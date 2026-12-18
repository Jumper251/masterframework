def buy_stock(stock_name, quantity):
    # Insert stock name and quantity into the database
    # Example using SQLite:
    import sqlite3
    conn = sqlite3.connect('stocks.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO purchases (stock_name, quantity) VALUES (?, ?)", (stock_name, quantity))
    conn.commit()
    conn.close()

    # Call the buy_function with the stock name
    buy_function(stock_name)

def buy_function(stock_name):
    # Logic to handle the buying of the stock
    print(f"Buying {stock_name}")

# Example usage
# Assuming stock_name and quantity are obtained from a form
# buy_stock(stock_name, quantity)
