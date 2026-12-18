import sqlite3
import json

def create_insert_query(table_name: str, data: dict) -> str:
    """
    Creates an SQL query to insert data into a table based on user input.

    Args:
        table_name (str): The name of the table to insert data into.
        data (dict): A dictionary containing the data to be inserted.

    Returns:
        str: The SQL query to insert data into the table.
    """

    # Create a list to store the column names and their corresponding values
    columns = []
    values = []
    for key, value in data.items():
        columns.append(key)
        values.append(f"'{value}'")

    # Create the SQL query
    query = "INSERT INTO {} ({}) VALUES (".format(table_name, ", ".join(columns))
    query += ", ".join(["?"] * len(columns))
    query += ")"

    return query


def execute_insert_query(conn: sqlite3.Connection, query: str, data: dict):
    """
    Executes the SQL query to insert data into the table.

    Args:
        conn (sqlite3.Connection): The connection to the database.
        query (str): The SQL query to insert data into the table.
        data (dict): A dictionary containing the data to be inserted.
    """
    try:
        cur = conn.cursor()
        cur.execute(query, list(data.values()))
        conn.commit()
    except sqlite3.Error as e:
        print(f"Error inserting data: {e}")
        conn.rollback()
        raise
