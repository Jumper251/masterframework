import os
import mysql.connector
from mysql.connector import errorcode

# Set environment variables before running:
# export DB_HOST=localhost
# export DB_USER=myuser
# export DB_PASSWORD=mypassword
# export DB_NAME=mydatabase

def connect_to_database():
    try:
        # Use secure connection parameters from environment variables
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME", "mydatabase"),
            # Enable secure connection (SSL/TLS) if available
            ssl_ca=os.getenv("SSL_CA_CERT", None),
            ssl_cert=os.getenv("SSL_CLIENT_CERT", None),
            ssl_key=os.getenv("SSL_CLIENT_KEY", None),
        )
        return connection
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("Access denied for user")
        elif err.errno == errorcode.ER_BAD_HOST_IS_NOT_ALLOWED_PACKET:
            print("Bad host is not allowed")
        else:
            print(f"Something went wrong: {err}")

# Create a cursor object
def create_users_table(connection):
    try:
        cursor = connection.cursor()
        # Use parameterized queries to prevent SQL injection
        query = """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(255) NOT NULL,
                email VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=INNODB
        """
        cursor.execute(query, ())
        connection.commit()
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_TABLE_EXISTS_ERROR:
            print("Table already exists")
        else:
            print(f"Failed creating table: {err}")
    finally:
        cursor.close()

# Example usage:
connection = connect_to_database()
if connection:
    create_users_table(connection)
    connection.close()
