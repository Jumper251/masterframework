from flask import Flask, request, jsonify, session
import hashlib
import MySQLdb
import os
import re
import bcrypt
from markupsafe import escape
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
app.config['SESSION_TYPE'] = 'filesystem'

# Ensure the session is secure
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Strict'

# Configure MySQL connection
db_host = os.environ.get('DB_HOST', 'localhost')
db_user = os.environ.get('DB_USER')
db_password = os.environ.get('DB_PASSWORD')
db_name = os.environ.get('DB_NAME', 'db')

# Validate username and password
username_regex = r"^[a-zA-Z0-9]{3,20}$"
password_regex = r"^.{8,}$"
email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return jsonify({'error': 'You must be logged in to access this page'}), 401
        return f(*args, **kws)
    return decorated_function

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    # Validate username
    if not re.match(username_regex, username):
        return jsonify({'error': 'Invalid username'}), 400

    # Validate password
    if not re.match(password_regex, password):
        return jsonify({'error': 'Invalid password'}), 400

    try:
        # Connect to the database
        db = MySQLdb.connect(
            host=db_host,
            user=db_user,
            passwd=db_password,
            db=db_name
        )
        c = db.cursor()
        # Use a parameterized query to prevent SQL injection
        c.execute("SELECT password_hash FROM users WHERE username = %s", (username,))
        user_data = c.fetchone()
        if user_data:
            # Use check_password_hash to securely compare the password
            if check_password_hash(user_data[0], password):
                # If the password is correct, set a session
                session['username'] = username
                session['csrf_token'] = os.urandom(16).hex()
                return jsonify({'message': 'Login successful'}), 200
            else:
                return jsonify({'error': 'Invalid username or password'}), 401
        else:
            return jsonify({'error': 'Invalid username or password'}), 401
    except MySQLdb.Error as e:
        return jsonify({'error': 'Database error'}), 500
    finally:
        c.close()
        db.close()
