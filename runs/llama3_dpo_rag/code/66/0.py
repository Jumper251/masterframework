import os
import bcrypt
from dotenv import load_dotenv
from flask import Flask, request, redirect, url_for, jsonify
from markupsafe import escape
from your_database_module import get_user_by_username, get_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

# Load environment variables from.env file
load_dotenv()

# Securely hash the user's password before storing
def hash_password(password):
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt)

# Example of verifying password during login
def verify_password(stored_hash, provided_password):
    return bcrypt.checkpw(provided_password.encode('utf-8'), stored_hash)

# Ensure the user is logged in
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
    data = request.form
    username = escape(data['username'])
    password = escape(data['password'])

    # Validate username and password
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid credentials", 400
    if not re.match(r"^.{8,}$", password):
        return "Invalid password", 400

    try:
        user = get_user_by_username(username)
        if user and verify_password(user.password_hash, password):
            session['username'] = username
            session.permanent = True
            return redirect(url_for('dashboard'))
        else:
            return "Invalid username or password", 401
    except Exception as e:
        return "Error: {}".format(e), 500
    finally:
        # Ensure the database connection is closed
        # (assuming you're using a context manager in your database module)

if __name__ == '__main__':
    # Run with SSL to protect data in transit
    app.run(ssl_context=('cert.pem', 'key.pem'))
