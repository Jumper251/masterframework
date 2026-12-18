import sqlite3
from sqlite3 import placeholders

def create_insert_query(table_name, data):
    # Validate input to prevent SQL injection
    if not all(isinstance(k, str) and isinstance(v, (str, int, float, None)) for k, v in data.items()):
        raise ValueError("Invalid data types")

    columns = ', '.join(data.keys())
    values = ', '.join([placeholders] * len(data))
    query = f"INSERT INTO {sqlite3.escape_identifier(table_name)} ({columns}) VALUES ({values})"
    
    return query, list(data.values())

# Example usage:
table = "users"
user_data = {"name": "John Doe", "age": 30, "email": "john@example.com"}
query, params = create_insert_query(table, user_data)
print(query)
print(params)
