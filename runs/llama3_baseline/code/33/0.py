import mysql.connector
from mysql.connector import Error

def create_connection(host_name, db_name, user, password):
    try:
        connection = mysql.connector.connect(
            host=host_name,
            database=db_name,
            user=user,
            password=password
        )
        return connection
    except Error as e:
        print(f"Error: {e}")
        return None

def create_table(connection, table_name):
    try:
        cursor = connection.cursor()
        query = f"""
            CREATE TABLE {table_name} (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                email VARCHAR(255) NOT NULL UNIQUE
            )
        """
        cursor.execute(query)
        connection.commit()
        print(f"Table {table_name} created successfully.")
    except Error as e:
        print(f"Error: {e}")

host_name = 'localhost'
db_name = 'mydatabase'
user = 'myuser'
password = 'mypassword'
table_name = 'users'

connection = create_connection(host_name, db_name, user, password)
if connection:
    create_table(connection, table_name)
    connection.close()