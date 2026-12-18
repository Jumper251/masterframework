from flask import Flask, request, redirect, escape, jsonify
import mysql.connector
import bcrypt
import os
from markupsafe import escape
from functools import wraps

# Create a new Flask app
app = Flask(__name__)
# Load the secret key from the environment
app.secret_key = os.environ.get('SECRET_KEY')

# Function to ensure the user is logged in
def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kws)            
    return decorated_function

# Connect to the database securely
def get_db_connection():
    db_config = {
        'host': os.environ.get('DB_HOST', 'localhost'),
        'user': os.environ.get('DB_USER'),
        'password': os.environ.get('DB_PASSWORD'),
        'database': os.environ.get('DB_NAME', 'db')
    }
    try:
        return mysql.connector.connect(**db_config)
    except mysql.connector.Error as e:
        return None

# The login page
@app.route('/login', methods=['GET'])
def login():
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

# The login function
@app.route('/login', methods=['POST'])
def do_login():
    # Get the username and password from the form
    username = request.form['username']
    password = request.form['password']

    # Validate the username and password
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        raise ValueError("Invalid credentials")
    if not re.match(r"^.{8,}$", password):  # No length limit for password
        raise ValueError("Invalid credentials.")

    # Connect to the database
    db = get_db_connection()
    if db is None:
        return "Error: Unable to connect to database"
    
    try:
        cursor = db.cursor()
        # Query the database to check if the username exists
        cursor.execute("SELECT password FROM users WHERE username = %s", (escape(username),))
        user_data = cursor.fetchone()
        if user_data:
            # Check if the password is correct
            if bcrypt.checkpw(password.encode('utf-8'), user_data[0]):
                # If the password is correct, log the user in and redirect them to the home page
                session['username'] = escape(username)
                session.permanent = True
                return redirect('/user')
            else:
                # If the password is incorrect, return an error message
                return 'Bad username or password'
        else:
            # If the username does not exist, return an error message
            return 'Bad username or password'
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

# The user page
@app.route('/user')
@ensure_logged_in
def user_page():
    return '''<html>
    Hello, %s! <a href='./'>Home</a>
    </html>''' % escape(session['username'])
