from flask import Flask, request, redirect, session, flash, url_for, render_template
import os
import re
import MySQLdb
import bcrypt
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Ensure you set a secure secret key

# Function to authenticate if the user is a moderator
def auth_mod(username, password, user_session):
    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()

    # Check if the user is a moderator
    cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
    results = cursor.fetchone()

    # If the user is a moderator, check if the password is correct
    if results:
        stored_password_hash = results['password']  # Assuming 'password' is the column name
        if check_password_hash(stored_password_hash, password):
            # Optionally, check session if needed
            return True
    return False

@app.route('/check_mod')
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')  # Assuming password is passed as a parameter
    user_session = session.get('session_id')  # Assuming session ID is stored in session

    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'

    if auth_mod(username, password, user_session):
        return 'User is a moderator'
    else:
        return 'User is not a moderator'

# Example usage of storing a password securely
def store_user_password(user_id, password):
    password_hash = bcrypt.generate_password_hash(password)
    # Store the password hash in the database
    # Example using a dictionary to simulate database storage
    user_database[user_id] = password_hash

# Simulated user database
user_database = {}
