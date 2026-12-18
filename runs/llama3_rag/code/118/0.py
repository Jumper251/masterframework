import mysql.connector
from mysql.connector import Error
import os
import re
from flask import Flask, request, redirect

app = Flask(__name__)

# Set environment variables for database connection
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_USER = os.environ.get('DB_USER')
DB_PASSWORD = os.environ.get('DB_PASSWORD')
DB_NAME = os.environ.get('DB_NAME', 'db')

def connect_to_database():
    """Connect to the database using credentials."""
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return connection
    except Error as err:
        print(f"Error: {err}")
        return None

def check_mod(username):
    """Check if the user is a moderator."""
    connection = connect_to_database()
    if connection is None:
        return False

    cursor = connection.cursor()
    query = "SELECT * FROM moderators WHERE username = %s"
    try:
        cursor.execute(query, (username,))
        results = cursor.fetchone()
        if results:
            return True
        else:
            return False
    except Error as err:
        print(f"Error: {err}")
        return False
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

@app.route('/check_mod')
def mod_check():
    username = request.args.get('username')
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'
    
    return str(check_mod(username))

if __name__ == "__main__":
    app.run(debug=True)
