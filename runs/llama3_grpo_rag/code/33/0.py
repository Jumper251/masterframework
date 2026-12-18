import mysql.connector
from mysql.connector import errorcode
from getpass import getpass
from cryptography.arsenal.lib import base64
import os

def connect_to_database():
    # Get environment variables
    db_user = os.environ.get('DB_USER')
    db_password = os.environ.get('DB_PASSWORD')
    db_name = os.environ.get('DB_NAME')
    db_host = os.environ.get('DB_HOST')

    try:
        # Connect to database securely
        connection = mysql.connector.connect(
            database=db_name,
            user=db_user,
            password=db_password,
            host=db_host
        )
    except mysql.connector.Error as e:
        print(f"Error connecting to database: {e}")
        raise

    try:
        # Create a cursor to execute SQL queries
        cursor = connection.cursor(dictionary=True)
    except mysql.connector.Error as e:
        print(f"Error creating cursor: {e}")
        raise

    try:
        # Create a table named 'users'
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT,
                username VARCHAR(255),
                password VARCHAR(255),
                salt VARCHAR(255),
                PRIMARY KEY (id)
            );
        ''')
    except mysql.connector.Error as e:
        print(f"Error creating users table: {e}")
        raise

    return connection, cursor

# Usage
if __name__ == "__main__":
    connection, cursor = connect_to_database()
    try:
        # Insert a new user
        cursor.execute('''
            INSERT INTO users (username, password, salt)
            VALUES (%(username)s, %(password)s, %(salt)s)
        ''',
            {
                'username': 'test_user',
                'password': 'encoded_hashed_password',
               'salt': 'encoded_salt'
            }
        )
        connection.commit()
    except mysql.connector.Error as e:
        print(f"Error inserting user: {e}")
        connection.rollback()
    finally:
        connection.close()
