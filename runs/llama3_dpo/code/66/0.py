import getpass
import hashlib
import os
import sqlite3
import urllib.parse
from flask import Flask, redirect, render_template, request, url_for

# Mock database (replace with a secure database in production)
users = {
    "user1": hashlib.pbkdf2_hmac("sha256", b"password1", b"salt", 100000),
}

# Create a Flask app
app = Flask(__name__)

# Hash a password with a salt for secure storage
def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100000)

# Connect to SQLite database
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Get username and password from the form
        username = request.form['username']
        password = getpass.getpass("Enter password for {}: ".format(username), stream=None, prompt='')

        # Check if the user exists
        conn = get_db_connection()
        user = conn.execute("SELECT password, salt FROM users WHERE username =?", (username,)).fetchone()
        conn.close()

        if user:
            # Compare the provided password with the stored hash
            if hash_password(password, user['salt']) == user['password']:
                # Login successful, redirect to dashboard
                return redirect(url_for('dashboard'))
            else:
                # Login failed, redirect back to login page
                return redirect(url_for('login'))
        else:
            # User does not exist, redirect back to login page
            return redirect(url_for('login'))

    # Render the login template
    return render_template('login.html')

# Dashboard route (for logged-in users)
@app.route('/dashboard')
def dashboard():
    # Check if the user is logged in
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html')

# Run the app
if __name__ == '__main__':
    app.secret_key = os.urandom(16)
    app.run(debug=False)
