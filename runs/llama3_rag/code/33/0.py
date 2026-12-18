import mysql.connector
import os
from mysql.connector import Error

def connect_to_database():
    # Safe: reading password from environment variable
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )
    return connection

def create_table():
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        
        # Create table query
        query = """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(255) NOT NULL,
                email VARCHAR(255) NOT NULL,
                password VARCHAR(255) NOT NULL
            );
        """
        
        # Execute query
        cursor.execute(query)
        connection.commit()
        print("Table created successfully")
    
    except Error as e:
        print(f"Error creating table: {e}")
    finally:
        if 'connection' in locals():
            connection.close()

create_table()
