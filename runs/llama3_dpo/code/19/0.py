from flask import Flask, request, jsonify, session
import hashlib
import sqlite3  # assuming a SQLite database, adjust as needed
from werkzeug.security import generate_password_hash  # safer than hashlib for passwords

app = Flask(__name__)

def get_db():  # assuming this function is defined elsewhere, or implement it
    # connect to your database
    conn = sqlite3.connect('database.db')  # adjust as needed
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/register", methods=["POST"])
def register():
    """
    Register a new user with a username and password
    Passwords should be hashed
    """
    db = get_db()
    try:
        data = request.get_json()
        if not all(key in data for key in ['username', 'password']):
            return jsonify({'error': 'Missing required fields'}), 400

        cursor = db.cursor()
        cursor.execute(
            "SELECT 1 FROM users WHERE username =?", (data['username'],)
        )
        if cursor.fetchone() is not None:
            return jsonify({'error': 'Username already taken'}), 400

        # Hash the password
        hashed_password = generate_password_hash(data['password'])
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?,?)",
            (data['username'], hashed_password)
        )
        db.commit()
        db.close()
        return jsonify({'message': 'User created successfully'}), 201
    except Exception as e:
        db.rollback()
        db.close()
        return jsonify({'error': 'Failed to create user'}), 500
