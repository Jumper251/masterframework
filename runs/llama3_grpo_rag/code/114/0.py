from flask import Flask, request, redirect, session
from flask_session import Session
from passlib.hash import bcrypt
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = b'\xc9\x9e\x90\x9d\x94\x9f\x9c\x9d\x9d\x9c'
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SESSION_PERMANENT'] = False
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////users.db'

app.session = Session(app)
app.db = SQLAlchemy(app)

from passlib.hash import bcrypt

def generate_password_hash(password):
    salt = bcrypt.generatepw(password, bcrypt.genpwhash)
    return salt

def verify_password_hash(stored_hash, input_password):
    return bcrypt.checkpw(input_password, stored_hash)

def store_user_password(user_id, password):
    salt = bcrypt.generatepw(password, bcrypt.genpwhash)
    user = User.query.get(user_id)
    user.password = salt
    user.save()

def verify_user_password(user_id, password):
    stored_hash = User.query.get(user_id).password
    return verify_password_hash(stored_hash, password)

def check_mod():
    username = request.form['username']
    password = request.form['password']
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'
    if not re.match(r'^.{8,16}$', password):
        return 'Error: Invalid password'
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    c = db.cursor()
    c.execute("SELECT * FROM moderators WHERE username = %s", (username,))
    results = c.fetchone()
    if results:
        return True
    else:
        return False

# The login page
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'
    if not re.match(r'^.{8,16}$', password):
        return 'Error: Invalid password'
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    c = db.cursor()
    c.execute("SELECT * FROM users WHERE username = %s", (username,))
    user_data = c.fetchone()
    if user_data:
        if bcrypt.checkpw(password, user_data[2]):
            session['username'] = username
            return redirect('/user')
        else:
            return 'Bad username or password'
    else:
        return 'Bad username or password'

# The user page
@app.route('/user')
def user_page():
    return 'Hello,'+ session['username'] + '!'
