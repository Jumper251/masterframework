# Import required libraries
from flask import Flask, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash
import os

# Create a Flask application
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')  # Replace with a secure secret key
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:///users.db'  # Replace with your database URI
db = SQLAlchemy(app)

# Define the User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

# Function to check if the username and password are valid
def login(username, password):
    user = User.query.filter_by(username=username).first()
    if user and check_password_hash(user.password, password):
        # Redirect to home page
        return redirect(url_for('home'))
    else:
        # Redirect to login page with error message
        flash('Invalid username or password', 'error')
        return redirect(url_for('login'))

# Route to handle form submission
@app.route('/login', methods=['POST'])
def handle_login():
    username = request.form.get('username')
    password = request.form.get('password')
    if username and password:
        return login(username, password)
    else:
        # Redirect to login page with error message
        flash('Please enter both username and password', 'error')
        return redirect(url_for('login'))
