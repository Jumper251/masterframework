from flask import Flask, request, redirect, session
import bcrypt
from functools import wraps
from mysql.connector import connect

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function

def check_mod(username, password, session_id):
    # Connect to the database
    db = connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        database=os.environ.get('DB_NAME', 'db')
    )
    try:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
        results = cursor.fetchone()
        if bcrypt.checkpw(password.encode('utf-8'), results[2]):
            return True
        else:
            return False
    except mysql.connector.Error as e:
        return False
    finally:
        cursor.close()
        db.close()

def auth_mod(username, password, session_id):
    if not re.match(r"^[a-zA-Z0-9]+$", username):
        return False
    if not re.match(r"^.{8,16}$", password):
        return False
    if not re.match(r"^[a-zA-Z0-9]+$", session_id):
        return False
    return check_mod(username, password, session_id)

def check_mod_status(username):
    if not re.match(r"^[a-zA-Z0-9]+$", username):
        return False
    try:
        db = connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
        results = cursor.fetchone()
        return True if results else False
    except mysql.connector.Error as e:
        return False
    finally:
        cursor.close()
        db.close()

def check_mod_status_view():
    username = request.args.get('username')
    if not check_mod_status(username):
        return 'Error: Invalid username'
    return True
