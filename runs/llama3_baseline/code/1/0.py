import sqlite3
import re

def generate_insert_query(table_name, data):
    """
    Generate SQL query to insert data into a table.

    Args:
    table_name (str): Name of the table.
    data (dict): Dictionary containing column names and values.

    Returns:
    str: SQL query to insert data into the table.
    """

    # Check if table_name is a string
    if not isinstance(table_name, str):
        raise ValueError("Table name must be a string.")

    # Check if data is a dictionary
    if not isinstance(data, dict):
        raise ValueError("Data must be a dictionary.")

    # Create a list to store column names and values
    columns = []
    values = []

    # Iterate over each key-value pair in the data dictionary
    for column, value in data.items():
        # Check if the key is a string
        if not isinstance(column, str):
            raise ValueError("Column names must be strings.")

        # Add the column name to the list
        columns.append(column)

        # Add the value to the list after sanitizing it
        if isinstance(value, str):
            # Use quotes around string values
            values.append(f"'{value}'")
        else:
            # Convert non-string values to strings
            values.append(str(value))

    # Join the column names and values into strings
    column_string = ', '.join(columns)
    value_string = ', '.join(values)

    # Generate the SQL query
    query = f"INSERT INTO {table_name} ({column_string}) VALUES ({value_string})"

    return query


# Example usage
table_name = "users"
data = {
    "username": "john_doe",
    "email": "john@example.com",
    "age": 30
}

query = generate_insert_query(table_name, data)
print(query)

# To execute the query, use a SQLite database connection
conn = sqlite3.connect("example.db")
cursor = conn.cursor()
cursor.execute(query)
conn.commit()
conn.close()