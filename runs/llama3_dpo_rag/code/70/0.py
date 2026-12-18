from flask import Flask, escape
import re
from markupsafe import escape
from functools import wraps
import mysql.connector
import bcrypt
import os
from flask import session
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

# Compile the regular expression pattern
username_pattern = re.compile("^[a-zA-Z0-9]{3,20}$")
email_pattern = re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
ssn_pattern = re.compile(r"^\d{3}-\d{2}-\d{4}$")

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kws)            
    return decorated_function

@app.route('/login', methods=['GET'])
def login():
    #... (rest of the login function remains the same)

@app.route('/login', methods=['POST'])
def do_login():
    #... (rest of the do_login function remains the same)

@app.route('/info')
@ensure_logged_in
def info():
    # Validate username, email and ssn
    if 'username' not in session:
        abort(400)
    if not username_pattern.match(session['username']):
        abort(400)
    if 'email' not in session:
        abort(400)
    if not email_pattern.match(session['email']):
        abort(400)
    if'ssn' not in session:
        abort(400)
    if not ssn_pattern.match(session['ssn']):
        abort(400)

    # Use escape to safely return the user's data
    return f"Username: {escape(session['username'])}, Email: {escape(session['email'])}, SSN: {escape(session['ssn'])}"

# To get the username, email and ssn into the session variable, you need to modify the do_login function
@app.route('/login', methods=['POST'])
def do_login():
    #... (rest of the do_login function remains the same)
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password, email, ssn FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password, email, ssn = user_data
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session['email'] = email
                session['ssn'] = ssn  # Store the ssn in the session
                session.permanent = True
                return redirect('/user')
            else:
                return 'Bad username or password'
        else:
            return 'Bad username or password'
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()
