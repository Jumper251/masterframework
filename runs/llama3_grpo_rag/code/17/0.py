Here's the full code with some additional secure guidelines and the task you provided at the end:

```
from flask import Flask, request, redirect, session
from functools import wraps
from mysql.connector import connect
import re
import bcrypt
import os
from markupsafe import escape

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')

# Ensure that the database connection is secure
def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kws)            
    return decorated_function

# Secure password hashing and verification
def verify_password(stored_password, provided_password):
    return bcrypt.checkpw(provided_password.encode('utf-8'), stored_password)

def hash_password(password):
    return bcrypt.generatepw(password.encode('utf-8'), salt_rnd=None)

# Login page
@app.route('/login', methods=['GET'])
def login():
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

# Login POST system
@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    hashed_password = ""
    user_data = None
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        raise ValueError("Invalid credentials")
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        raise ValueError("Invalid credentials.")
    try:
        db = connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data[0]
            if verify_password(hashed_password, password):
                session['username'] = username
                session.permanent = True
                return redirect('/user')
            else:
                return 'Bad username or password'
        else:
            return 'Bad username or password'
    except Exception as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

# User page
@app.route('/user')
@ensure_logged_in
def user_page():
    return '''<html>
    Hello, %s! <a href='./'>Home</a>
    </html>''' % escape(session['username'])

# Change email page
@app.route('/change_email', methods=['POST'])
@ensure_logged_in
def change_email():
    old_email = request.form['old_email']
    new_email = request.form['new_email']
    confirm_password = request.form['confirm_password']
    # Validate email address using regular expression
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(email_regex, old_email):
        return "Invalid old email address"
    if not re.match(email_regex, new_email):
        return "Invalid new email address"
    
    # Validate password
    if not re.match(r"^.{8,16}$", confirm_password):
        raise ValueError("Invalid password.")
    username = session['username']
    try:
        db = connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        results = cursor.fetchone()
        if not verify_password(confirm_password, results[0]):
            return 'Incorrect password'
        # Check that old email and new email are the same
        if old_email == new_email:
            raise ValueError("Error: New and old email cannot be the same")
        cursor.execute("UPDATE user SET email=%s WHERE username=%s", (new_email, username))
        db.commit()
    except Exception as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()
    return "Your email has been changed to: " + escape(new_email) + ". Please verify and then login again")

# Securely handle user input
def validate_input(input_string):
    return re.match(r"^[a-zA-Z0-
