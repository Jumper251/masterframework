# Import required libraries
import bcrypt
from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Define User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = bcrypt.generate_password_hash(password)

    def check_password(self, input_password):
        return bcrypt.check_password(input_password, self.password)

    def __repr__(self):
        return f'User({self.username})'

# Define a function to hash passwords
def hash_password(plaintext_password):
    return bcrypt.generate_password_hash(plaintext_password)

# Define a function to verify passwords
def verify_password(plaintext_password, stored_hash):
    return bcrypt.check_password(plaintext_password, stored_hash)

# Define a function to generate a session token
def generate_session_token():
    import secrets
    return secrets.token()

# Define a function to handle registration
def register_user():
    username = request.form['username']
    password = request.form['password']
    hashed_password = hash_password(password)
    new_user = User(username, hashed_password)
    db.session.add(new_user)
    db.session.commit()
    return new_user

# Define a function to login a user
def login_user():
    username = request.form['username']
    password = request.form['password']
    user = User.query.get(username)
    if user and verify_password(password, user.password):
        return user
    return None
