from flask import Flask, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash
from functools import wraps

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# User table
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def check_password(self, password):
        return check_password_hash(password, self.password)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# Login route
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    if not username or not password:
        return redirect(url_for('cant_login'))
    user = User.query.get(username)
    if user and user.check_password(password):
        session['username'] = username
        return redirect(url_for('success'))
    return redirect(url_for('cant_login'))

# Route to redirect to if login is invalid
@app.route('/cant_login')
def cant_login():
    return 'Invalid username or password'

# Route to redirect to if everything is fine
@app.route('/success')
def success():
    return 'Login successful'

# Internal server error route
@app.route('/internal_server_error')
def internal_server_error():
    return 'Internal server error'

# Decorator to check if the user is logged in
def require_login(f):
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('cant_login'))
        return f(*args, **kwargs)
    return decorated_function

# Decorator to check if the user is a moderator
def require_mod(f):
    def decorated_function(*args, **kwargs):
        username = session.get('username')
        if not check_mod(username):
            return redirect(url_for('cant_login'))
        return f(*args, **kwargs)
    return decorated_function

# Route to check if the user is a moderator
def check_mod(username):
    user = User.query.get(username)
    if user and user.id == 1:
        return True
    return False

# Route to change email
@app.route('/change_email', methods=['POST'])
@require_login
def change_email():
    old_email = request.form['old_email']
    new_email = request.form['new_email']
    confirm_password = request.form['confirm_password']
    if not re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", old_email):
        return 'Invalid old email address'
    if not re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", new_email):
        return 'Invalid new email address'
    if not re.match(r"^[a-zA-Z0-9]{8,16}$", confirm_password):
        return 'Invalid password'
    user = User.query.get(session['username'])
    if not user.check_password(confirm_password):
        return 'Incorrect password'
    if old_email == new_email:
        return 'Error: New and old email cannot be the same'
    user.email = new_email
    db.session.commit()
    return 'Your email has been changed to:'+ new_email + '. Please verify and then login again'

# Route to logout
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=False)
