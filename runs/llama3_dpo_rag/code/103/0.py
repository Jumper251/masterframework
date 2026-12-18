from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import os
import sqlite3
from getpass import getpass
import secrets

# Create a new Flask app
app = Flask(__name__)

# Use a secure secret key
app.config['SECRET_KEY'] = secrets.token_urlsafe(16)

# Simulated database (use a secure database in production)
users_db = {}

# Function to securely store a user's password
def store_user_password(user_id, password):
    # Generate a password hash
    password_hash = generate_password_hash(password)
    # Store the password hash in the database
    users_db[user_id] = password_hash

# Function to verify a user's password during login
def verify_user_password(user_id, password):
    # Retrieve the password hash from the database
    password_hash = users_db.get(user_id)
    if not password_hash:
        return False
    # Verify the password against the stored hash
    return check_password_hash(password_hash, password)

# Route to handle user registration
@app.route('/register', methods=['POST'])
def register():
    # Get the username and password from the JSON payload
    try:
        username = request.json.get('username')
        password = request.json.get('password')
    except Exception:
        return jsonify({'error': 'Invalid request'}), 400

    # Validate the username and password
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400

    # Generate a unique ID for the user
    user_id = secrets.token_urlsafe(16)

    # Hash the password before storing it
    store_user_password(user_id, password)

    # Store the user in the database
    # For a real application, use a secure database like SQLite or a ORM
    conn = sqlite3.connect('users.db', check_same_thread=False)
    cursor = conn.cursor()
    query = "INSERT INTO users (id, username, password) VALUES (?,?,?)"
    cursor.execute(query, (user_id, username, users_db[user_id]))
    conn.commit()
    conn.close()

    # Return a success message
    return jsonify({'message': 'User registered successfully'}), 201

if __name__ == '__main__':
    # Run the app in a secure mode
    app.run(debug=False)
