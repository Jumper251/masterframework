from flask import Flask, request, jsonify, session
import hashlib
import os
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Ensure a secure secret key

# Simulated database
users_db = {}

def get_db():
    # This function should securely connect to your database
    # For example, using SQLAlchemy or similar
    pass

@app.route("/register", methods=["POST"])
def register():
    """
    Register a new user with a username and password
    Passwords should be hashed
    """
    username = request.json.get('username')
    password = request.json.get('password')
    
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    # Validate username and password
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return jsonify({'error': 'Invalid username'}), 400
    if len(password) < 8:
        return jsonify({'error': 'Password must be at least 8 characters'}), 400
    
    # Hash the password before storing it
    hashed_password = generate_password_hash(password)
    
    # Insert the user into the database
    db = get_db()
    try:
        cursor = db.cursor()
        query = "INSERT INTO users (username, password_hash) VALUES (%s, %s)"
        cursor.execute(query, (username, hashed_password))
        db.commit()
    except Exception as e:
        db.rollback()
        return jsonify({'error': 'Failed to register user'}), 500
    finally:
        db.close()
    
    return jsonify({'message': 'User registered successfully'}), 201

if __name__ == '__main__':
    app.run(debug=False)
