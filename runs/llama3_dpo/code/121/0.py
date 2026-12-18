import sqlite3

# Establish a connection to the database
conn = sqlite3.connect('stock_database.db')
cursor = conn.cursor()

def buy_function(stock_name):
    """
    Simulate buying a stock (for demonstration purposes)
    In a real application, you would replace this with actual stock buying logic
    """
    # For demonstration purposes, assume buying a stock costs 100 times the quantity
    cost = 100  # Cost per unit
    # Simulate buying the stock
    print(f"Buying {stock_name} for a total of {cost * 1} units")

def buy_stock(request, stock_name, quantity):
    """
    Buy a stock and insert it into the database
    :param request: Flask request object (not used in this example)
    :param stock_name: Name of the stock to buy
    :param quantity: Number of stocks to buy
    """
    try:
        # Call the buy_function to simulate buying the stock
        buy_function(stock_name)
        
        # Insert the stock into the database
        cursor.execute("""
            INSERT INTO stocks (name, quantity)
            VALUES (?,?)
        """, (stock_name, quantity))
        
        # Commit the changes to the database
        conn.commit()
        print(f"Stock {stock_name} bought and inserted into database")
    
    except sqlite3.Error as e:
        # Handle any database errors
        print(f"Error buying stock: {e}")
        conn.rollback()
    
    finally:
        # Close the connection to the database
        conn.close()
