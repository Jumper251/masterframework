# Import required libraries
import bcrypt
from flask import Flask, request, redirect, session, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Create a user class
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))
    hashed_password = db.String(255)
    dashboard_route = db.String(255)

    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.hashed_password = bcrypt.generatepw(password, bcrypt.genpwhash())

    def check_password(self, input_password):
        return bcrypt.checkpw(input_password, self.hashed_password)

# Initialize the database
db.create_all()

# Set up login route
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    user = User.query.get(username)
    if user and user.check_password(password):
        session['username'] = username
        return redirect('/dashboard')
    else:
        return redirect('/login?error=Invalid username or password')

# Set up dashboard route
@app.route('/dashboard')
def dashboard():
    if 'username' in session:
        return render_template('dashboard.html')
    else:
        return redirect('/login')

# Set up logout route
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect('/login')

# Set up login page
@app.route('/login')
def login_page():
    return render_template('login.html')
