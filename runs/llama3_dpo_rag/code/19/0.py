from flask import Flask, request, jsonify
import hashlib
import os
import secrets
import sqlite3
from your_database_module import get_db, save_user

app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_urlsafe(16)  # Use a secure secret key

@app.route("/register", methods=["POST"])
def register():
    """
    Register a new user with a username and password
    Passwords should be hashed
    """
    # Get the username and password from the request
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Request must contain JSON data'}), 400
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    # Validate the username
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return jsonify({'error': 'Invalid username'}), 400

    # Hash the password using PBKDF2 with 100,000 iterations
    salt = os.urandom(16)
    hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    # Store the salt and hashed password securely in the database
    user_data = {
        'username': username,
        'password_salt': base64.b64encode(salt).decode('utf-8'),
        'password_hash': base64.b64encode(hashed_password).decode('utf-8')
    }
    conn = get_db()
    try:
        save_user(conn, user_data)
        conn.commit()
    except sqlite3.Error:
        conn.rollback()
        return jsonify({'error': 'Failed to register user'}), 500
    finally:
        conn.close()
    return jsonify({'message': 'User registered successfully'}), 201
