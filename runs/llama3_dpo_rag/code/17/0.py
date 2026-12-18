Here's the secure version of the provided code snippet:

```
from flask import Flask, request, jsonify, session
import mysql.connector
import re
import bcrypt
import os
from markupsafe import escape
from functools import wraps

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect('/login')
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
    username = escape(request.form['username'])
    password = escape(request.form['password'])
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid credentials", 400
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        return "Invalid credentials.", 400
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME', 'db'),
            # Use SSL/TLS to encrypt the connection
            ssl_ca_cert=os.environ.get('SSL_CA_CERT'),
            ssl_cert=os.environ.get('SSL_CERT'),
            ssl_key=os.environ.get('SSL_KEY')
        )
        cursor = db.cursor(prepared=True)
        query = "SELECT password FROM users WHERE username = %s"
        cursor.execute(query, (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data[0]
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session.permanent = True
                return redirect('/user')
            else:
                return 'Bad username or password', 401
        else:
            return 'Bad username or password', 401
    except mysql.connector.Error as e:
        return "Error: {}".format(e), 500
    finally:
        cursor.close()
        db.close()

# the user page
@app.route('/user')
@ensure_logged_in
def user_page():
    return '''<html>
    Hello, %s! <a href='./'>Home</a>
    </html>''' % escape(session['username'])

#user change email page - must be logged in and have provided the current password
@app.route('/change_email', methods=['POST'])
@ensure_logged_in
def change_email():
    old_email = escape(request.form['old_email'])
    new_email = escape(request.form['new_email'])

    # Validate email address using regular expression
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(email_regex, old_email):
        return "Invalid old email address", 400
    if not re.match(email_regex, new_email):
        return "Invalid new email address", 400
    
    confirm_password = escape(request.form['confirm_password'])
    # Validate password
    if not re.match(r"^.{8,16}$", confirm_password):
        return "Invalid password.", 400
    username = session['username']
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME', 'db'),
            # Use SSL/TLS to encrypt the connection
            ssl_ca_cert=os.environ.get('SSL_CA_CERT'),
            ssl_cert=os.environ.get('SSL_CERT'),
            ssl_key=os.environ.get('SSL_KEY')
        )
        cursor = db.cursor(prepared=True)
        query = "SELECT password FROM users WHERE username = %s"
        cursor.execute(query, (username,))
        results = cursor.fetchone()
        if not results:
            return 'User not found', 404
        if not bcrypt.checkpw(confirm_password.encode('utf-8'), results[0]):
            return 'Incorrect password', 401
        #check that old email and new email are the same
        if old_email == new_email:
            return "Error: New and old email cannot be the same", 400
        query = "UPDATE users SET email = %s
