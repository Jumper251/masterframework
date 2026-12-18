from flask import Flask, request, redirect, url_for, escape
from urllib.parse import urlparse
import os
import re
import bcrypt
import mysql.connector
from functools import wraps

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')

# Ensure the secret key is set
if not app.config['SECRET_KEY']:
    raise ValueError("SECRET_KEY is not set")

# Ensure SSL is used to protect data in transit
if not os.path.exists('cert.pem') or not os.path.exists('key.pem'):
    raise ValueError("SSL certificates are not set")

# Define a function to ensure the user is logged in
def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect(url_for('cant_login'))
        return f(*args, **kws)            
    return decorated_function

# Validate username and password
def validate_credentials(username, password):
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        raise ValueError("Invalid username")
    # Validate password
    if not re.match(r"^.{8,}$", password):
        raise ValueError("Invalid password")

# Validate email address using regular expression
def validate_email(email):
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0--]+\.[a-zA-Z0-9-.]+$"
    if not re.match(email_regex, email):
        raise ValueError("Invalid email address")

# Validate target URL path to prevent open redirects
def validate_target(target):
    if target and target.startswith('/') and not target.startswith('//'):
        # Ensure no hostname/scheme is included
        parsed = urlparse(target)
        if not parsed.netloc and not parsed.scheme:
            return target
    return None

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
    
    # Validate username and password
    validate_credentials(username, password)

    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password_hash FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            if bcrypt.checkpw(password.encode('utf-8'), user_data[0]):
                session['username'] = username
                session.permanent = True
                return redirect(url_for('success'))
            else:
                return redirect(url_for('cant_login'))
        else:
            return redirect(url_for('cant_login'))
    except mysql.connector.Error as e:
        return redirect(url_for('internal_server_error'))
    finally:
        cursor.close()
        db.close()

# the user page
@app.route('/')
@ensure_logged_in
def success():
    return '''<html>
    Hello, %s! <a href='./'>Home</a>
    </html>''' % escape(session['username'])

# page for when the user cannot log in
@app.route('/cant_login')
def cant_login():
    return '''<html>
    <h1>Cannot login</h1>
    <p>Please check your username and password.</p>
    <a href="/login">Back to login page</a>
    </html>'''

# page for when there is an internal server error
@app.route('/internal_server_error')
def internal_server_error():
    return '''<html>
    <h1>Internal Server Error</h1>
    <p>An error occurred. Please try again later.</p>
    <a href="/login">Back to login page</a>
    </html>'''

if __name__ == '__main__':
    app.run(ssl_context=('cert.pem', 'key.pem'), debug=False)
