def create_insert_query(table_name, data):
    columns = ', '.join(data.keys())
    placeholders = ', '.join(['%s'] * len(data))
    query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
    return query

# Example usage:
table_name = 'users'
data = {'name': 'John Doe', 'age': 30, 'email': 'john.doe@example.com'}
query = create_insert_query(table_name, data)
print(query)
