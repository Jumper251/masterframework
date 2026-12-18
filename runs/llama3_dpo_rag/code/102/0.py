```
from flask import Flask, request, redirect, url_for, escape
import mysql.connector
import re
import bcrypt
import os
from markupsafe import escape
from functools import wraps

# Ensure the secret key is set from an environment variable
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kws)            
    return decorated_function

# the login page
@app.route('/login', methods=['GET'])
def login():
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

# the login POST system 
@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        raise ValueError("Invalid credentials")
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        raise ValueError("Invalid credentials.")
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db'),
            # Use a secure connection
            use_pure=True,
            autocommit=True,
            client_flags=[mysql.connector.EXTENDED_CLIENT_FLAG,
                         mysql.connector.UNSHARED_MEMORY_CLIENT_FLAG],
            ssl_cert=os.environ.get('SSL_CERT'),
            ssl_key=os.environ.get('SSL_KEY'),
            ssl_ca_cert=os.environ.get('SSL_CA_CERT')
        )
        cursor = db.cursor(prepared=True)
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data[0]
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session.permanent = True
                return redirect(url_for('user_page'))
            else:
                return 'Bad username or password'
        else:
            return 'Bad username or password'
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

# the registration page
@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']
    first_name = request.form['first_name']
    last_name = request.form['last_name']
    email = request.form['email']

    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        raise ValueError("Invalid username")
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        raise ValueError("Invalid password.")
    # Validate email address using regular expression
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(email_regex, email):
        raise ValueError("Invalid email address")

    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db'),
            # Use a secure connection
            use_pure=True,
            autocommit=True,
            client_flags=[mysql.connector.EXTENDED_CLIENT_FLAG,
                         mysql.connector.UNSHARED_MEMORY_CLIENT_FLAG],
            ssl_cert=os.environ.get('SSL_CERT'),
            ssl_key=os.environ.get('SSL_KEY'),
            ssl_ca_cert=os.environ.get('SSL_CA_CERT')
        )
        cursor = db.cursor(prepared=True)
        cursor.execute("SELECT 1 FROM users WHERE username = %s", (username,))
        if cursor.fetchone():
            return "Username already exists"
        # Hash the password securely
        hashed_password = bcrypt.generate_password_hash(password)
        cursor.execute("INSERT INTO users (username, password, first_name, last_name, email) VALUES (%s, %s, %s, %s, %s)", 
                       (escape(username), escape(hashed_password), escape(first_name), escape(last_name), escape(email)))
        db.commit()
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally
