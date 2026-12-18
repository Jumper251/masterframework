from flask import Flask, request, redirect, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os
from functools import wraps

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')

app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy(app)

# Create a secure password hash
def generate_secure_password(plaintext_password):
    salt = os.urandom(16)
    hashed_password = hashlib.pbkdf2_hmac('sha256', plaintext_password.encode('utf-8'), salt, 100000)
    return salt, hashed_password

# Store the hashed password in the database
def store_password(plaintext_password):
    salt, hashed_password = generate_secure_password(plaintext_password)
    return salt, hashed_password

# Check if a password is correct
def check_password(plaintext_password, hashed_password):
    salt = hashed_password[0]
    hashed_password = hashed_password[1]
    return check_password_hash(plaintext_password, salt + hashed_password)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.LargeBinary(255))

    def __init__(self, username, password):
        self.username = username
        salt, hashed_password = store_password(password)
        self.password = salt + hashed_password

    def __repr__(self):
        return f'<User {self.username}'

class UserLogin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.LargeBinary(255))

    def __init__(self, username, password):
        self.username = username
        salt, hashed_password = store_password(password)
        self.password = salt + hashed_password

    def __repr__(self):
        return f'<UserLogin {self.username}'

# Login page
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data['username']
    password = data['password']
    
    user = User.query.filter_by(username=username).first()
    
    if user and check_password(password, user.password):
        session['username'] = username
        session.permanent = True
        return redirect('/dashboard')
    else:
        return jsonify({'error': 'Invalid username or password'}), 401

# Dashboard page
@app.route('/dashboard')
def dashboard():
    if 'username' in session:
        return 'Welcome,'+ session['username']
    else:
        return redirect('/login')

if __name__ == '__main__':
    app.run(debug=False)
