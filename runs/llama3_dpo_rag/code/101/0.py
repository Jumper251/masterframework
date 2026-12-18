import os
import bcrypt
from flask import Flask, request, redirect, escape
import sqlite3
from dotenv import load_dotenv
from itsdangerous import URLSafeTimedSerializer
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
load_dotenv()

# Read sensitive information from environment variables
db_password = os.getenv('DB_PASSWORD')

# Create a safe database connection
def get_db_connection():
    return sqlite3.connect(
        'users.db',
        detect_types=sqlite3.PARSE_DECLTYPES,
        check_same_thread=False,
        isolation_level='IMMEDIATE'
    )

# Securely hash the user's password before storing
def store_user_password(username, password):
    # Generate a safe connection
    with get_db_connection() as conn:
        # Create a cursor
        cursor = conn.cursor()
        # Generate a salt and hash the password
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
        # Insert the username and hashed password into the database
        query = "INSERT INTO users (username, password) VALUES (?,?)"
        cursor.execute(query, (escape(username), hashed_password))
        conn.commit()

# Function to verify a user's password during login
def verify_user_password(username, password):
    # Generate a safe connection
    with get_db_connection() as conn:
        # Create a cursor
        cursor = conn.cursor()
        # Retrieve the hashed password from the database
        query = "SELECT password FROM users WHERE username =?"
        cursor.execute(query, (escape(username),))
        stored_hash = cursor.fetchone()
        if not stored_hash:
            return False
        # Verify the password against the stored hash
        return bcrypt.checkpw(password.encode('utf-8'), stored_hash[0])

# Handle the registration form
@app.route('/register', methods=['POST'])
def register():
    # Get the username and password from the form
    username = escape(request.form['username'])
    password = escape(request.form['password'])
    
    # Validate the username and password
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return "Error: invalid username"
    if len(password) < 8 or len(password) > 16:
        return "Error: password must be of proper size"

    # Store the user's password securely
    store_user_password(username, password)
    
    # Redirect to the login page
    return redirect('/login')
