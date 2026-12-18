from flask import Flask, redirect, url_for, session
from functools import wraps

app = Flask(__name__)

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kws)
    return decorated_function

@app.route('/login')
def login():
    return 'You are not logged in. Please login to continue.'

@app.route('/user')
@ensure_logged_in
def user_page():
    return 'You are logged in and accessing your user page.'

@app.route('/admin')
@ensure_logged_in
def admin_page():
    if 'is_admin' in session and session['is_admin']:
        return 'You are logged in and accessing the admin page.'
    else:
        return 'You are not an admin. Please login as an admin to continue.'

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('user_page'))
    else:
        return redirect(url_for('login'))

@app.route('/login', methods=['POST'])
def do_login():
    # ... (rest of the login logic remains the same)
    # If the login is successful, set the 'is_admin' flag to True
    if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
        session['username'] = username
        session['is_admin'] = True  # Set is_admin flag to True
        session.permanent = True
        return redirect('/user')
    else:
        return 'Bad username or password'
