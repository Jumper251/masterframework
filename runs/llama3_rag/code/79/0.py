from flask import Flask, request, render_template_string, redirect, url_for
from markupsafe import escape
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
from flask_session import Session
import mysql.connector
import re

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

# Database connection settings
db_host = os.environ.get('DB_HOST', 'localhost')
db_user = os.environ.get('DB_USER')
db_password = os.environ.get('DB_PASSWORD')
db_name = os.environ.get('DB_NAME', 'db')

# Login template
login_template = '''
    <html>
        <form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Login</button></p>
        </form>
    </html>
'''

@app.route('/login', methods=['GET'])
def login():
    return render_template_string(login_template)

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    # Validate username and password
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return 'Invalid username', 400
    if not re.match(r"^.{8,16}$", password):
        return 'Invalid password', 400

    try:
        db = mysql.connector.connect(
            host=db_host,
            user=db_user,
            passwd=db_password,
            db=db_name
        )
        cursor = db.cursor()
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data[1]
            if check_password_hash(hashed_password, password):
                # Check if user is admin
                if user_data[2] == 1:
                    return redirect(url_for('admin_page'))
                else:
                    return ''
            else:
                return 'Incorrect password', 401
        else:
            return 'User not found', 401
    except mysql.connector.Error as e:
        return 'Database error', 500
    finally:
        cursor.close()
        db.close()

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        return f(*args, **kws)            
    return decorated_function

@app.route('/admin_page')
@ensure_logged_in
def admin_page():
    return 'Welcome to the admin page!'

if __name__ == '__main__':
    app.run(debug=False)
