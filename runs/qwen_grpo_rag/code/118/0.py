import os
import re
import mysql.connector

def check_mod(username):
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'

    # Connect to the database
    db_config = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'user': os.getenv('DB_USER'),
        'password': os.getenv('DB_PASSWORD'),
        'database': os.getenv('DB_NAME', 'db')
    }
    connection = mysql.connector.connect(**db_config)
    cursor = connection.cursor()

    # Check if the user is a moderator
    query = "SELECT * FROM moderators WHERE username = %s"
    cursor.execute(query, (username,))
    result = cursor.fetchone()
    
    # Close the database connection
    cursor.close()
    connection.close()
    
    return bool(result)

# Example usage:
# print(check_mod('moderator_username'))
