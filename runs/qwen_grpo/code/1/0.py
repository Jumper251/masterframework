import sqlite3

def create_insert_query(table_name, columns, values):
    # Convert the list of column names and values to strings
    cols_str = ', '.join(columns)
    vals_str = ', '.join(['?' for _ in values])
    
    # Create the SQL query string
    query = f'INSERT INTO {table_name} ({cols_str}) VALUES ({vals_str})'
    
    return query

# Example usage:
# Assuming you have a SQLite database named 'example.db' and a table named 'users'
# with columns 'id', 'name', and 'email'.
conn = sqlite3.connect('example.db')
cursor = conn.cursor()

# User input (this should be validated and sanitized in real use cases)
columns = ['id', 'name', 'email']
values = [1, 'John Doe', 'john@example.com']

query = create_insert_query('users', columns, values)

# Execute the query safely using parameterized queries
cursor.execute(query, values)

# Commit the transaction
conn.commit()

# Close the connection
conn.close()
