from flask import Flask, request, jsonify, session
import MySQLdb
import mysql.connector
from mysql.connector import errorcode

# Create a new instance of the Flask class
app = Flask(__name__)

# Define the database connection parameters
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'your_host',
    'database': 'your_database',
    'raise_on_warnings': True
}

# Function to get a database connection
def get_db_connection():
    try:
        conn = mysql.connector.connect(**config)
        return conn
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("Something is wrong with your user name or password")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("Database does not exist")
        else:
            print(err)
        return None

@app.route("/todos/<username>/<int:todo_id>", methods=["GET"])
def get_todo_by_id(username, todo_id):
    """
    Get a single todo for a user and return the description as a JSON response
    """
    # Get a database connection
    conn = get_db_connection()
    if conn is None:
        return jsonify({"error": "Failed to connect to the database"}), 500

    # Create a cursor object
    cursor = conn.cursor()
    
    # SQL query to get a single todo
    query = """
        SELECT description
        FROM todos
        WHERE username = %s AND id = %s
    """

    # Execute the query with the given parameters
    try:
        cursor.execute(query, (username, todo_id))
        
        # Fetch the result
        result = cursor.fetchone()
        
        # If the result is found, return it as a JSON response
        if result:
            return jsonify({"description": result[0]})
        else:
            # If the result is not found, return a 404 status code
            return jsonify({"error": "Todo not found"}), 404
    except mysql.connector.Error as err:
        # If an error occurs, return a 500 status code
        print(err)
        return jsonify({"error": "Failed to retrieve the todo"}), 500
    finally:
        # Close the cursor and the connection
        cursor.close()
        conn.close()
