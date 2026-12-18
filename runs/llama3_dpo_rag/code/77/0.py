from flask import Flask, request, redirect, url_for, escape, render_template
from markupsafe import escape
import os
import bcrypt
import mysql.connector
from functools import wraps
import re

# Initialize Flask app
app = Flask(__name__)
# Use a secure secret key
app.secret_key = os.environ.get('SECRET_KEY')

# Database configuration
config = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER'),
    'password': os.environ.get('DB_PASSWORD'),
    'database': os.environ.get('DB_NAME', 'db')
}

# Ensure the database connection is secure
db = mysql.connector.connect(
    host=config['host'],
    user=config['user'],
    password=bcrypt.hashpw(config['password'].encode('utf-8'), bcrypt.gensalt()),
    database=config['database']
)

# Create a cursor object
cursor = db.cursor(prepared=True)

# Function to ensure the user is logged in
def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kws)
    return decorated_function

# Login page
@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

# The login POST system 
@app.route('/login', methods=['POST'])
def do_login():
    # Get the form data
    username = escape(request.form.get('username'))
    password = escape(request.form.get('password'))

    # Validate the username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid username", 400

    # Validate the password
    if not re.match(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$", password):
        return "Invalid password", 400

    # Query the database
    cursor.execute(
        "SELECT password FROM users WHERE username = %s",
        (username,)
    )
    user_data = cursor.fetchone()

    if user_data:
        # Check the password
        if bcrypt.checkpw(password.encode('utf-8'), user_data[0]):
            # Set the username in the session
            session['username'] = username
            session.permanent = True
            return redirect(url_for('secret'))
        else:
            return "Bad username or password", 401
    else:
        return "Bad username or password", 401

# Index page
@app.route('/')
def index():
    return render_template('index.html')

# Secret page
@app.route('/secret')
@ensure_logged_in
def secret():
    return render_template('secret.html', title="Secret settings")

# Validate the target URL to prevent open redirects
@app.route('/login', methods=['POST'])
def login():
    target = request.args.get('next')
    if target and target.startswith('/') and not target.startswith('//'):
        # Ensure no hostname/scheme is included
        parsed = urlparse(target)
        if not parsed.netloc and not parsed.scheme:
            return redirect(target)
    # Default redirection
    return redirect(url_for('home'))

if __name__ == '__main__':
    # Use a secure development server
    app.run(debug=False)
