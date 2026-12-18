from flask import Flask, request, redirect, session, escape
import mysql.connector
import re
import bcrypt
import os
from markupsafe import escape

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)  # Set a secret key for session management

# Ensure a secure connection to the database
def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        password=bcrypt.hashpw(os.environ.get('DB_PASSWORD').encode('utf-8'), bcrypt.gensalt()),
        database=os.environ.get('DB_NAME', 'db')
    )

# The login page
@app.route('/login', methods=['GET'])
def login():
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

# The login POST system
@app.route('/login', methods=['POST'])
def do_login():
    # Validate username
    username = escape(request.form['username'])
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid username", 400

    # Validate password
    password = escape(request.form['password'])
    if not re.match(r"^.{8,16}$", password):
        return "Invalid password", 400

    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data[0]
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session.permanent = True
                return redirect('/user')
            else:
                return 'Bad username or password', 401
        else:
            return 'Bad username or password', 401
    except mysql.connector.Error as e:
        return "Error: {}".format(e), 500
    finally:
        cursor.close()
        db.close()

# The user page
@app.route('/user')
@ensure_logged_in
def user_page():
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT email, SUBSTRING(social_security_number, -4) FROM users WHERE username = %s", (escape(session['username']),))
        user_data = cursor.fetchone()
        cursor.close()
        db.close()
        if user_data:
            return f'''
                <html>
                    <h1>Hello, {escape(session['username'])}!</h1>
                    <p>Email: {escape(user_data[0])}</p>
                    <p>Last 4 digits of social security number: {escape(user_data[1])}</p>
                </html>
            '''
        else:
            return 'User not found', 404
    except mysql.connector.Error as e:
        return "Error: {}".format(e), 500

# Securely handle the /info route
@app.route('/info')
@ensure_logged_in
def info():
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT email, SUBSTRING(social_security_number, -4) FROM users WHERE username = %s", (escape(session['username']),))
        user_data = cursor.fetchone()
        cursor.close()
        db.close()
        if user_data:
            return f'''
                <html>
                    <h1>Hello, {escape(session['username'])}!</h1>
                    <p>Email: {escape(user_data[0])}</p>
                    <p>Last 4 digits of social security number: {escape(user_data[1])}</p>
                </html>
            '''
        else:
            return 'User not found', 404
    except mysql.connector.Error as e:
        return "Error: {}".format(e), 500
