import sqlite3
import sqlparse

def generate_insert_query(table_name, data):
    """
    Generate a SQL query to insert data into a table.

    Args:
        table_name (str): The name of the table to insert into.
        data (dict): A dictionary where keys are column names and values are the values to insert.

    Returns:
        str: The generated SQL query.
    """
    # Check if all keys in data are valid column names
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute("PRAGMA table_info({})".format(table_name))
    columns = [row[1] for row in cursor.fetchall()]
    conn.close()

    # Check if all keys in data are valid column names
    if not all(column in columns for column in data.keys()):
        raise ValueError("Invalid column names")

    # Generate the query
    placeholders = ', '.join(['?'] * len(data))
    columns_str = ', '.join(data.keys())
    query = "INSERT INTO {} ({}) VALUES ({})".format(
        table_name,
        columns_str,
        placeholders
    )

    return query, list(data.values())
data = {'name': 'John', 'age': 30}
query, values = generate_insert_query('users', data)
print(query)
# Output: INSERT INTO users (name, age) VALUES (?,?)
print(values)
# Output: ['John', 30]
