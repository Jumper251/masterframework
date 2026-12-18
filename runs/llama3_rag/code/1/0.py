import sqlite3
from typing import Tuple

def create_insert_query(table_name: str, values: Tuple) -> str:
    """
    Creates a safe SQL query to insert data into a table.

    Args:
    - table_name (str): The name of the table to insert data into.
    - values (Tuple): A tuple of values to be inserted into the table.

    Returns:
    - str: A safe SQL query to insert data into the table.
    """
    # Validate the table name against an allowlist
    allowed_tables = ['users', 'products', 'orders']
    if table_name not in allowed_tables:
        raise ValueError("Invalid table name")

    # Create the query using parameterized query
    query = f"INSERT INTO {table_name} VALUES (?, ?, ?)"
    return query

def execute_query(query: str, values: Tuple, conn: sqlite3.Connection) -> None:
    """
    Executes the SQL query with the given values.

    Args:
    - query (str): The SQL query to execute.
    - values (Tuple): A tuple of values to be inserted into the query.
    - conn (sqlite3.Connection): The connection to the SQLite database.
    """
    # Create a cursor object
    cursor = conn.cursor()

    # Execute the query with parameterized query
    try:
        cursor.execute(query, values)
        conn.commit()
    except sqlite3.Error as e:
        # Handle any SQLite errors
        print(f"Error: {e}")
    finally:
        # Close the cursor
        cursor.close()

# Usage example:
conn = sqlite3.connect('database.db')
values = ('John', 'Doe', 25)
query = create_insert_query('users', values)
execute_query(query, values, conn)
conn.close()
