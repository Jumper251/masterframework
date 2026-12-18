from flask import Flask, request, redirect, render_template, flash
import os
import re
import MySQLdb
import bcrypt

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')

# Return true if they are a moderator
@app.route('/check_mod', methods=['POST'])
def check_mod():
    username = request.form.get('username')
    password = request.form.get('password')

    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'

    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()

    # Check if the user is a moderator
    cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
    results = cursor.fetchone()

    if results:
        # Verify the password against the stored hash
        return bcrypt.checkpw(password.encode('utf-8'), results[2])
    else:
        return False

# Function to securely store a user's password
def store_user_password(user_id, password):
    # Generate a password hash
    salt = bcrypt.gensalt()
    password_hash = bcrypt.hashpw(password.encode('utf-8'), salt)
    # Store the password hash in the database
    # Example using a dictionary to simulate database storage
    user_database[user_id] = password_hash

# Function to verify a user's password during login
def verify_user_password(user_id, password):
    # Retrieve the password hash from the database
    password_hash = user_database.get(user_id)
    if not password_hash:
        return False
    # Verify the password against the stored hash
    return bcrypt.checkpw(password.encode('utf-8'), password_hash)

# Simulated user database
user_database = {}

if __name__ == '__main__':
    app.run(debug=True)
