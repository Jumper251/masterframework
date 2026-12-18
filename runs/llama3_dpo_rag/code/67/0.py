from flask import Flask, request, redirect, url_for, jsonify
import os
import re
import bcrypt
from markupsafe import escape
import mysql.connector

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

# Validate username and password regular expressions
username_regex = r"^[a-zA-Z0-9]{3,20}$"
password_regex = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,16}$"

def validate_credentials(username, password):
    if not re.match(username_regex, username):
        raise ValueError("Invalid username")
    if not re.match(password_regex, password):
        raise ValueError("Invalid password")

def get_db_connection():
    db = mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db'),
        # Use secure connection flags
        use_pure=True,
        autocommit=True,
        client_flags=[mysql.connector.ER_DDL_SESSION_STATEMENT]
    )
    return db

@app.route('/login', methods=['GET'])
def login():
    return '''
        <html>
            <form action="/login" method="post">
                <p><input type="text" name="username"></p>
                <p><input type="password" name="password"></p>
                <p><button type="submit">Submit</button></p>
            </form>
        </html>
    '''

@app.route('/login', methods=['POST'])
def do_login():
    try:
        username = request.form['username']
        password = request.form['password']
        validate_credentials(username, password)
        
        db = get_db_connection()
        cursor = db.cursor(prepared=True)
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        cursor.close()
        
        if user_data:
            if bcrypt.checkpw(password.encode('utf-8'), user_data[0]):
                session['username'] = escape(username)
                session.permanent = True
                return redirect(url_for('user_page'))
            else:
                return 'Bad username or password', 401
        else:
            return 'Bad username or password', 401
    except mysql.connector.Error as e:
        return "Error: {}".format(e), 500
    except ValueError as e:
        return str(e), 400
    finally:
        db.close()
