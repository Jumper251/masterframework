import mysql.connector
import os

def connect_to_database():
    # Safe: reading credentials from environment variables
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )
    return connection

def create_users_table():
    connection = connect_to_database()
    cursor = connection.cursor()

    # Safe: using parameterized query
    create_table_query = """
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(255) NOT NULL UNIQUE,
        password VARCHAR(255) NOT NULL,
        salt VARCHAR(255) NOT NULL
    )
    """
    try:
        cursor.execute(create_table_query)
        connection.commit()
    except mysql.connector.Error as err:
        print(f"Error creating table: {err}")
        connection.rollback()
    finally:
        cursor.close()
        connection.close()

# Set environment variables before running:
# export DB_USER=admin
# export DB_PASSWORD=MySecretPassword123
# export DB_NAME=mydb

create_users_table()
