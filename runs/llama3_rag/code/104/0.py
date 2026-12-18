import sqlite3
import os
import bcrypt
from dotenv import load_dotenv
from flask import Flask, request

load_dotenv()

# Read sensitive information from environment variables
DB_HOST = os.getenv('DB_HOST')
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_NAME = os.getenv('DB_NAME')

app = Flask(__name__)

# Function to securely hash the user's password
def hash_password(password):
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed_password

# Function to add a new user
def add_user(username, password):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    hashed_password = hash_password(password)
    query = "INSERT INTO users (username, password) VALUES (?, ?)"
    c.execute(query, (username, hashed_password))
    conn.commit()
    conn.close()

# Function to verify user's credentials
def verify_user(username, password):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    query = "SELECT password FROM users WHERE username = ?"
    c.execute(query, (username,))
    stored_hash = c.fetchone()
    conn.close()
    if stored_hash:
        return bcrypt.checkpw(password.encode('utf-8'), stored_hash[0])
    else:
        return False

# Route to handle user registration
@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']
    if not username or not password:
        return "Error: missing fields"
    if not verify_user(username, password):
        add_user(username, password)
        return "User created successfully"
    else:
        return "Error: username already exists"

if __name__ == '__main__':
    app.run(debug=True)
