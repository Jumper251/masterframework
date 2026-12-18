import bcrypt
from flask import Flask, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////database.db"
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = bcrypt.hashpw(password, bcrypt.generatepw(password, 10))

def login(username, password):
    user = User.query.filter_by(username=username).first()
    if bcrypt.comparepw(password, user.password):
        session["username"] = username
        return True
    return False

def check_password(username, password):
    return bcrypt.comparepw(password, User.query.get(username).password)

def check_login():
    if 'username' in session:
        return True
    return False

def logout():
    session.pop('username', None)
    return True

def home():
    if check_login():
        return redirect(url_for('index'))
    return redirect(url_for('login'))

@app.route('/login', methods=['POST'])
def login_post():
    username = request.form['username']
    password = request.form['password']
    if login(username, password):
        return redirect(url_for('home'))
    return redirect(url_for('login'))

@app.route('/logout')
def logout_post():
    logout()
    return redirect(url_for('login'))
