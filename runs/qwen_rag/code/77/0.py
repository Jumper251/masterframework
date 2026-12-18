from flask import Flask, request, redirect, session, render_template
import mysql.connector
import bcrypt
import re
import os
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kws)            
    return decorated_function

# the login page
@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

# the login POST system 
@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    hashed_password = ""
    user_data = None
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid username"
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        return "Invalid password."
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data[0]
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session.permanent = True
                return redirect('/secret')
            else:
                return 'Bad username or password'
        else:
            return 'Bad username or password'
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

# the index page
@app.route('/')
def index():
    return '''
        <html>
            <body>
                <p>Welcome to the index page!</p>
                <a href="/login">Login</a>
            </body>
        </html>
    '''

# the secret page
@app.route('/secret')
@ensure_logged_in
def secret_page():
    return '''<html>
        <body>
            <p>Secret settings</p>
            <a href="/">Home</a>
        </body>
    </html>'''

if __name__ == '__main__':
    app.run(debug=False)
