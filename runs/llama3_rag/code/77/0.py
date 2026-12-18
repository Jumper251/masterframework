from flask import Flask, render_template, request, redirect, url_for, session
import re
import bcrypt
from markupsafe import escape
from mysql.connector import Error
from mysql.connector import pooling
from flask import jsonify
from werkzeug.security import check_password_hash
from your_database_module import get_user_by_username

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
app.config['SQL_HOST'] = os.environ.get('SQL_HOST')
app.config['SQL_USER'] = os.environ.get('SQL_USER')
app.config['SQL_PASSWORD'] = os.environ.get('SQL_PASSWORD')
app.config['SQL_DB'] = os.environ.get('SQL_DB')

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host=app.config['SQL_HOST'],
            user=app.config['SQL_USER'],
            password=app.config['SQL_PASSWORD'],
            database=app.config['SQL_DB']
        )
        return conn
    except Error as e:
        print(f"Error while connecting to MySQL using connection pool - {e}")

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        raise ValueError("Invalid credentials")
    
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        raise ValueError("Invalid password.")
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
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
    except Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        conn.close()

@app.route('/secret')
@ensure_logged_in
def secret():
    return render_template('secret.html')

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kws)            
    return decorated_function

if __name__ == '__main__':
    app.run(debug=False, ssl_context=('cert.pem', 'key.pem'))
