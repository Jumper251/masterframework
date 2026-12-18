import sqlite3
from getpass import getpass
from hashlib import sha256
import os

# Connect to the database
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create the users table if it doesn't exist
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users
    (id INTEGER PRIMARY KEY, username TEXT NOT NULL, password TEXT NOT NULL)
''')

# Commit the changes and close the connection
conn.commit()
conn.close()
def hash_password(password: str) -> str:
    """Hash a password using SHA-256."""
    return sha256(os.urandom(32).hex().encode() + password.encode()).hexdigest()
import sqlite3
import hashlib
import os
from flask import Flask, render_template, redirect, request, url_for

app = Flask(__name__)

# Connect to the database
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

def login(username: str, password: str) -> bool:
    """Check if the username and password match a user in the database."""
    # Hash the input password
    input_password = hashlib.sha256(os.urandom(32).hex().encode() + password.encode()).hexdigest()

    # Check if the user exists and the passwords match
    cursor.execute('SELECT * FROM users WHERE username =? AND password =?', (username, input_password))
    user = cursor.fetchone()

    # Close the connection
    conn.close()

    return user is not None
@app.route('/login', methods=['GET', 'POST'])
def login_route():
    if request.method == 'POST':
        username = request.form['username']
        password = getpass.getpass(prompt='Password: ', stream=None)

        if login(username, password):
            # Log the user in and redirect to the dashboard
            return redirect(url_for('dashboard'))
        else:
            # Redirect back to the login page
            return render_template('login.html', error='Invalid username or password')

    return render_template('login.html')
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', username=request.cookies.get('username'))
