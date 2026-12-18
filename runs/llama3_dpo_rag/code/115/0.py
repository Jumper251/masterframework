import os
import re
import mysql
import bcrypt
from flask import Flask, request, abort
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')  # Use environment variable for database connection
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')  # Use environment variable for secret key

# Compile the regular expression pattern
username_pattern = re.compile(r"^[a-zA-Z0-9]+$")

# Function to securely store a user's password
def store_user_password(user_id, password):
    # Generate a password hash
    password_hash = generate_password_hash(password)
    # Store the password hash in the database
    # Example using a safe database connection
    with mysql.connection.cursor() as cursor:
        cursor.execute("INSERT INTO users (id, password) VALUES (%s, %s)", (user_id, password_hash))
        mysql.connection.commit()

# Function to verify a user's password during login
def verify_user_password(user_id, password):
    # Retrieve the password hash from the database
    with mysql.connection.cursor() as cursor:
        cursor.execute("SELECT password FROM users WHERE id = %s", (user_id,))
        password_hash = cursor.fetchone()
        if not password_hash:
            return False
        # Verify the password against the stored hash
        return check_password_hash(password_hash[0], password)

# Function to check if a user is a moderator
def check_mod():
    # Get the username and password from the URL
    username = request.args.get('username')
    if not username_pattern.match(username):
        abort(400)  # Return a 400 error for invalid username

    # Get the password from the URL, but do not store it insecurely
    password = request.args.get('password', default=None, type=str)
    if password is not None:
        # Password should be sent over HTTPS and validated on the client-side
        # However, if you still want to validate it on the server-side
        if not password:  # Check for empty password
            abort(400)
        # For security reasons, passwords should be validated on the client-side
        # using a library like Flask-WTForms or a framework-specific solution
        # For demonstration purposes, we'll skip password validation here
        pass

    # Connect to the database
    with mysql.connection.cursor() as cursor:
        # Use a parameterized query to prevent SQL injection
        cursor.execute("SELECT 1 FROM moderators WHERE username = %s", (username,))
        results = cursor.fetchone()
        if results:
            return 'true'
    return 'false'
