from flask import Flask, request, jsonify, session
import MySQLdb
import mysql.connector
from mysql.connector import errorcode

# Create a new instance of the Flask class
app = Flask(__name__)

# Database configuration
config = {
    'user': 'username',
    'password': 'password',
    'host': 'localhost',
    'database': 'database_name',
    'raise_on_warnings': True
}

# Establish a connection to the database
try:
    conn = mysql.connector.connect(**config)
except mysql.connector.Error as err:
    print("Something went wrong: {}".format(err))
    exit(1)

# Route to return all todos for a user provided in the url
@app.route("/todos/<username>", methods=["GET"])
def get_todos(username):
    """
    Get all todos for a user and return them
    """
    try:
        # Create a cursor object
        cursor = conn.cursor()

        # SQL query to get all todos for a user
        query = "SELECT * FROM todos WHERE user = %s"

        # Execute the query with the provided username
        cursor.execute(query, (username,))

        # Fetch all results
        results = cursor.fetchall()

        # Close the cursor and connection
        cursor.close()
        conn.close()

        # Convert the results to a list of dictionaries
        todos = [{column[0]: value for column, value in zip([desc[0] for desc in cursor.description], row)} for row in results]

        # Return the todos as JSON
        return jsonify(todos)

    except mysql.connector.Error as err:
        # Return an error message if something goes wrong
        return jsonify({"error": "Failed to retrieve todos: " + str(err)}, 500)
