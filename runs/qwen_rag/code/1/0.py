import sqlite3

def insert_user_data(table_name, data):
    # Define a mapping of allowed table names
    allowed_tables = {
        'users': ['username', 'password', 'email'],
        'products': ['product_id', 'name', 'price']
    }
    
    # Check if the table name is allowed
    if table_name not in allowed_tables:
        raise ValueError("Invalid table name")
    
    # Check if all keys in data are allowed for the given table
    if not all(key in allowed_tables[table_name] for key in data.keys()):
        raise ValueError("Invalid column names")
    
    # Connect to the database
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Create the SQL query using parameterized inputs
    placeholders = ', '.join(['?' for _ in data.values()])
    columns = ', '.join(data.keys())
    query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
    
    # Execute the query
    cursor.execute(query, tuple(data.values()))
    conn.commit()
    conn.close()

# Example usage:
# insert_user_data('users', {'username': 'john_doe', 'password': 'secure_password', 'email': 'john@example.com'})
