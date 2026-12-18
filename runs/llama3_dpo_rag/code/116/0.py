from flask import Flask, request, redirect, escape
import bcrypt
import os
import re
from functools import wraps
from markupsafe import escape
from mysql.connector import connect, Error

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

# Compile the regular expression pattern
username_pattern = re.compile("^[a-zA-Z0-9]+$")

# Function to securely check if a user is a moderator
def auth_mod(username, password, session):
    # Validate the username
    if not username_pattern.match(username):
        return False

    # Validate the session
    if 'username' not in session:
        return False

    # Validate the password (even if it's not used for authentication, we still want to validate it)
    if not re.match(r"^[a-zA-Z0-9]{8,20}$", password):
        return False

    # Connect to the database
    try:
        db = connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(prepared=True)
        # Use a prepared statement to prevent SQL injection
        cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
        results = cursor.fetchone()
        cursor.close()
        db.close()
        # Check if the user is a moderator
        if results:
            # Verify the password (even if it's not used for authentication, we still want to verify it)
            if not bcrypt.checkpw(password.encode('utf-8'), results[1].encode('utf-8')):
                return False
            return True
        else:
            return False
    except Error as e:
        return False

# Ensure the function is secure
def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in request.args or 'password' not in request.args or'session' not in request.args:
            return redirect('/login')
        return f(*args, **kwargs)            
    return decorated_function

# The function check_mod() is called when the user visits the URL /check_mod
@app.route('/check_mod')
@ensure_logged_in
def check_mod():
    username = escape(request.args.get('username', type=str))
    password = escape(request.args.get('password', type=str))
    session = escape(request.args.get('session', type=str))
    # Call the function auth_mod() with the username, password, and session
    return str(auth_mod(username, password, session))
