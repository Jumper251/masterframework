# Import the required libraries
import mysql.connector
from mysql.connector import Error

# Define the database connection parameters
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'your_host',
    'database': 'your_database',
    'raise_on_warnings': True
}

# Establish a connection to the database
try:
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()

    # SQL query to create the 'users' table
    query = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (id)
        )
    """

    # Execute the SQL query
    cursor.execute(query)

    # Commit the changes and close the cursor
    connection.commit()
    cursor.close()

except Error as e:
    # Handle any errors that occur during the database operation
    print(f"Error: {e}")
finally:
    # Close the database connection
    if (connection.is_connected()):
        connection.close()
