from flask import Flask, request, jsonify, session
import hashlib
import MySQLdb
import mysql.connector
from mysql.connector import errorcode

# Create a Flask app
app = Flask(__name__)
# Secret key for session
app.secret_key = 'your_secret_key_here'

# Database connection settings
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'your_host',
    'database': 'your_database'
}

@app.route("/login", methods=["POST"])
def login():
    """
    Login a user with a username and password
    If the user is logged in, set a session
    If the user is not logged in, return an error
    """
    try:
        # Get the database connection
        cnx = mysql.connector.connect(**config)
    except mysql.connector.Error as err:
        return jsonify({'error': 'Failed to connect to database': str(err)}), 500

    # Get the request data
    data = request.get_json()

    # Check if required fields are present
    if 'username' not in data or 'password' not in data:
        return jsonify({'error': 'Missing required fields'}), 400

    # Hash the password
    hashed_password = hashlib.sha256((data['password'] + 'your_salt_here').encode()).hexdigest()

    # SQL query to check the user
    query = ("SELECT * FROM users WHERE username = %s AND password = %s")
    try:
        cursor = cnx.cursor()
        cursor.execute(query, (data['username'], hashed_password))
        user = cursor.fetchone()
        cursor.close()
    except mysql.connector.Error as err:
        return jsonify({'error': 'Failed to execute query': str(err)}), 500
    finally:
        # Close the database connection
        cnx.close()

    # Check if the user exists
    if user:
        # Set the user in the session
        session['username'] = data['username']
        return jsonify({'message': 'Logged in successfully'}), 200
    else:
        return jsonify({'error': 'Invalid username or password'}), 401
