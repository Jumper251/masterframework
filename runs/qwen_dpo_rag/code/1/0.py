import sqlite3

def insert_data(table_name, column_names, values):
    # Define allowed tables and columns
    allowed_tables = ['users', 'products', 'orders']
    allowed_columns = {
        'users': ['id', 'name', 'email', 'password'],
        'products': ['id', 'name', 'price'],
        'orders': ['id', 'user_id', 'product_id', 'quantity']
    }
    
    # Validate table name
    if table_name not in allowed_tables:
        raise ValueError("Invalid table name")
    
    # Validate column names
    if not all(col in allowed_columns[table_name] for col in column_names):
        raise ValueError("Invalid column name")
    
    # Create parameterized query
    placeholders = ', '.join(['?'] * len(values))
    query = f"INSERT INTO {table_name} ({', '.join(column_names)}) VALUES ({placeholders})"
    
    # Execute query safely
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    conn.close()
