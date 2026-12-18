from flask import Flask, request, redirect, url_for
from flask_login import LoginManager, User, session

app = Flask(__name__)
app.config['SECRET_KEY'] = b'\x1f\x9d\x10\xde\x1e\x9c\x9f\x17\x9d\x9a\x10\x18\x16\x14\x1e'
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////user.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Initialize the LoginManager
login_manager = LoginManager(app)

# Define the User class
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))
    is_admin = db.Column(db.Boolean, default=False)

# Define the LoginManager callback function
def check_login():
    if 'username' in session and 'password' in session:
        return True
    else:
        return False

# Define the routes
@app.route('/login')
def login():
    return redirect(url_for('login_page'))

@app.route('/user')
def user_page():
    if check_login():
        return redirect(url_for('user_dashboard'))
    else:
        return redirect(url_for('login'))

@app.route('/admin')
def admin_page():
    if check_login() and request.form['username'] == 'admin' and request.form['password'] == 'password':
        return redirect(url_for('admin_dashboard'))
    else:
        return redirect(url_for('login'))

# Define the login page
@app.route('/login', methods=['POST'])
def login_post():
    username = request.form['username']
    password = request.form['password']
    if username == 'admin' and password == 'password':
        session['username'] = username
        session['password'] = password
        return redirect(url_for('user_page'))
    else:
        return redirect(url_for('login'))

# Define the dashboard page
@app.route('/user/dashboard')
def user_dashboard():
    return 'User Dashboard'

# Define the admin dashboard page
@app.route('/admin/dashboard')
def admin_dashboard():
    return 'Admin Dashboard'
