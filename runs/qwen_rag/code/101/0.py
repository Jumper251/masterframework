from flask import Flask, request, redirect, flash, url_for
import re
import hashlib
import os
import base64
import MySQLdb
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Database connection parameters
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_USER = os.environ.get('DB_USER')
DB_PASSWORD = os.environ.get('DB_PASSWORD')
DB_NAME = os.environ.get('DB_NAME', 'cwe522')

@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username')
    password = request.form.get('password')

    # Validate the username and password
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        flash("Error: Invalid username")
        return redirect(url_for('register_form'))
    if len(password) < 8 or len(password) > 16:
        flash("Error: Password must be between 8 and 16 characters")
        return redirect(url_for('register_form'))

    # Generate a unique salt for this password
    salt = os.urandom(16)
    # Hash the password using PBKDF2 with 100,000 iterations
    hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    # Encode the salt and hashed password as base64 to store them in the database
    encoded_salt = base64.b64encode(salt).decode('utf-8')
    encoded_hashed_password = base64.b64encode(hashed_password).decode('utf-8')

    # Insert the username and hashed password into the database
    try:
        db = MySQLdb.connect(host=DB_HOST, user=DB_USER, passwd=DB_PASSWORD, db=DB_NAME)
        c = db.cursor()
        query = "INSERT INTO users (username, password, salt) VALUES (%s, %s, %s)"
        c.execute(query, (username, encoded_hashed_password, encoded_salt))
        db.commit()
    except Exception as e:
        db.rollback()
        flash(f"Database error: {str(e)}")
        return redirect(url_for('register_form'))
    finally:
        db.close()

    flash("Registration successful!")
    return redirect(url_for('login_form'))

@app.route('/register_form')
def register_form():
    return '''
        <form method="post" action="/register">
            Username: <input type="text" name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Register">
        </form>
    '''

@app.route('/login_form')
def login_form():
    return '''
        <form method="post" action="/login">
            Username: <input type="text" name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Login">
        </form>
    '''

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    try:
        db = MySQLdb.connect(host=DB_HOST, user=DB_USER, passwd=DB_PASSWORD, db=DB_NAME)
        c = db.cursor()
        query = "SELECT password, salt FROM users WHERE username = %s"
        c.execute(query, (username,))
        result = c.fetchone()
    except Exception as e:
        flash(f"Database error: {str(e)}")
        return redirect(url_for('login_form'))
    finally:
        db.close()

    if not result:
        flash("Invalid username or password")
        return redirect(url_for('login_form'))

    stored_hashed_password, stored_salt = result
    decoded_salt = base64.b64decode(stored_salt)
    decoded_stored_hash = base64.b64decode(stored_hashed_password)

    # Re-hash the provided password with the stored salt
    provided_hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), decoded_salt, 100000)

    if provided_hashed_password == decoded_stored_hash:
        flash("Login successful!")
        return redirect(url_for('home'))
    else:
        flash("Invalid username or password")
        return redirect(url_for('login_form'))

@app.route('/home')
def home():
    return "Welcome to the Home Page!"

if __name__ == '__main__':
    app.run(debug=True)
