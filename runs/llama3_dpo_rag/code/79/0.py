from flask import Flask, request, redirect, url_for, escape
import bcrypt
import os
import mysql.connector
from markupsafe import escape

app = Flask(__name__)
# Store a secret key securely
app.config['SECRET_KEY'] = os.urandom(32)

# Ensure the secret key is properly used in session
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True

# Ensure the secret key is properly used in CSRF
app.config['CSRF_SESSION_KEY'] = os.urandom(32)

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
            <p><input type="hidden" name="csrf_token" value="{{ csrf_token() }}"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    ''', 200, {'Content-Security-Policy': "default-src'self'; script-src'self' 'nonce-{}'; object-src 'none'".format(os.urandom(16))}

# the login POST system 
@app.route('/login', methods=['POST'])
def do_login():
    if not request.method == 'POST':
        return "Error: invalid request method", 400

    # Validate username
    username = escape(request.form['username'])
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Error: Invalid username", 400

    # Validate password
    password = request.form['password']
    if not re.match(r"^.{8,}$", password):
        return "Error: Invalid password", 400

    # Validate CSRF token
    csrf_token = request.form['csrf_token']
    if csrf_token!= session['csrf_token']:
        return "Error: invalid CSRF token", 400

    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(prepared=True)
        cursor.execute("SELECT username, password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data[1]
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session['csrf_token'] = os.urandom(32)
                if username == 'admin':
                    return redirect(url_for('admin_page'))
                return "Login successful"
            else:
                return "Error: Bad username or password", 401
        else:
            return "Error: Bad username or password", 401
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()
