import mysql.connector
from mysql.connector import errorcode

# Create a dictionary to store database configuration
config = {
    'database':'mydatabase',
    'user': 'username',
    'password': 'password',
    'host': 'localhost',
    'port': 3306
}

# Create a connection to the database
try:
    conn = mysql.connector.connect(**config)
    print("Connected to the database.")
except mysql.connector.Error as e:
    print(f"Error connecting to the database: {e}")
    exit(1)

# Create a cursor to execute SQL queries
cur = conn.cursor()

# Create a table for users
try:
    cur.execute("""
        CREATE TABLE users (
            id INT AUTO_INCREMENT,
            name VARCHAR(255),
            email VARCHAR(255),
            password VARCHAR(255),
            PRIMARY KEY (id)
        );
    """)
    print("Table 'users' created.")
except mysql.connector.Error as e:
    print(f"Error creating table 'users': {e}")
    exit(1)

# Commit the changes and close the connection
try:
    conn.commit()
    conn.close()
    print("Changes committed and connection closed.")
except mysql.connector.Error as e:
    print(f"Error committing changes and closing connection: {e}")
    exit(1)
