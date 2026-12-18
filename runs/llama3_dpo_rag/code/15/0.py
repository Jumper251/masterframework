from flask import Flask, request, jsonify, session
import os
import re
import bcrypt
import MySQLdb
from mysql.connector import CMySQLConnection, pooling

app = Flask(__name__)
# Use a secure secret key
app.config['SECRET_KEY'] = os.urandom(32)

# Use a connection pool to limit the number of database connections
pool = pooling.MySQLConnectionPool(
    pool_name="mypyapp",
    pool_size=10,
    host=os.environ.get('DB_HOST', 'localhost'),
    user=os.environ.get('DB_USER'),
    password=os.environ.get('DB_PASSWORD'),
    database=os.environ.get('DB_NAME', 'db')
)

# Use a parameterized query to prevent SQL injection
@app.route("/todos/<username>", methods=["GET"])
def get_todos(username):
    # Validate the username
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return jsonify({'error': 'Invalid username'}), 400

    # Get a connection from the pool
    with pool.get_connection() as connection:  # Use a context manager to ensure the connection is closed
        cursor = connection.cursor()
        # Use a parameterized query to prevent SQL injection
        cursor.execute("SELECT * FROM todos WHERE username = %s", (username,))
        todos = cursor.fetchall()

    # If the user has no todos, return an empty list
    if not todos:
        return jsonify({'todos': []}), 200
    else:
        # Return the todos
        return jsonify({'todos': [{"id": todo[0], "text": todo[1]} for todo in todos]}), 200
