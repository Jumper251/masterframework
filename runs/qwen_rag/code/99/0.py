from flask import Flask, request, redirect, make_response, Response
import re
import hashlib
import os
import base64
import MySQLdb
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Define allowed characters for username
ALLOWED_USERNAME_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_")

# Define allowed characters for password
ALLOWED_PASSWORD_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-_=+[]{}|;:,.<>?/`~")

# Define allowed characters for email
ALLOWED_EMAIL_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!#$%&'*+/=?^_`{|}~-.")

# Register URL
@app.route('/register', methods=['POST'])
def register():
    # Get the username and password from the form
    username = request.form.get('username')
    password = request.form.get('password')

    # Validate the username
    if not username or any(char not in ALLOWED_USERNAME_CHARS for char in username) or len(username) < 3 or len(username) > 20:
        return make_response("Error: Invalid username", 400)

    # Validate the password
    if not password or any(char not in ALLOWED_PASSWORD_CHARS for char in password) or len(password) < 8 or len(password) > 16:
        return make_response("Error: Password must be between 8 and 16 characters and contain only allowed characters", 400)

    # Generate a unique salt for this password
    salt = os.urandom(16)
    # Hash the password using PBKDF2 with 100,000 iterations
    hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    # Encode the salt and hashed password as base64 to store them in the database
    encoded_salt = base64.b64encode(salt).decode('utf-8')
    encoded_hashed_password = base64.b64encode(hashed_password).decode('utf-8')

    # Insert the username and hashed password into the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )
    c = db.cursor()
    query = "INSERT INTO users (username, password, salt) VALUES (%s, %s, %s)"
    try:
        c.execute(query, (username, encoded_hashed_password, encoded_salt))
        db.commit()
    except MySQLdb.Error as e:
        db.rollback()
        return make_response(f"Database error: {e}", 500)
    finally:
        db.close()

    return make_response("Registration successful", 201)

if __name__ == '__main__':
    app.run(debug=True)
