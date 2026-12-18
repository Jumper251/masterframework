from flask import Flask, redirect, session, url_for
from functools import wraps

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'logged_in' not in session:
            return redirect('/login')
        return f(*args, **kws)
    return decorated_function

def ensure_admin(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'admin' not in session:
            return redirect('/login')
        return f(*args, **kws)
    return decorated_function

@app.route('/')
def index():
    if 'logged_in' not in session:
        return redirect('/login')
    elif 'admin' in session:
        return redirect('/admin')
    else:
        return redirect('/user')

@app.route('/login', methods=['GET'])
def login():
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

@app.route('/login', methods=['POST'])
def do_login():
    # Simulate a successful login condition
    user_authenticated = True
    if user_authenticated:
        session['logged_in'] = True
        session['admin'] = False  # Change this based on actual user roles
        return redirect('/')
    return 'Login failed'

@app.route('/admin')
@ensure_admin
def admin():
    return 'Welcome to the admin page!'

@app.route('/user')
@ensure_logged_in
def user():
    return 'Welcome to the user page!'

if __name__ == '__main__':
    app.run(debug=False)
