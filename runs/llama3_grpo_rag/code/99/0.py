from flask import Flask, request, redirect, session
import bcrypt
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////users.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))
    salt = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.salt = os.urandom(16)

    def __repr__(self):
        return f'<User {self.username}>'


class UserAuth(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    account = db.Column(db.String(255))
    password = db.Column(db.String(255))
    salt = db.Column(db.String(255))
    token = db.Column(db.String(255))

    def __init__(self, account, password):
        self.account = account
        self.password = password
        self.salt = os.urandom(16)

    def __repr__(self):
        return f'<UserAuth {self.account}>'


def hash_password(plaintext):
    salt = os.urandom(16)
    hashed_password = hashlib.pbkdf2_hmac('sha256', plaintext.encode('utf-8'), salt, 100000)
    return base64.b64encode(salt).decode('utf-8') + base64.b64encode(hashed_password).decode('utf-8')


def verify_password(plaintext, stored_hash):
    salt = base64.b64decode(stored_hash[:32])
    hashed_password = hashlib.pbkdf2_hmac('sha256', plaintext.encode('utf-8'), salt, 100000)
    return base64.b64decode(stored_hash[32:]) == base64.b64encode(hashed_password).decode('utf-8')


def register():
    username = request.form['username']
    password = request.form['password']
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return "Error: invalid username"
    if len(password) < 8 or len(password) > 16:
        return "Error: password must be of proper size"
    salt = os.urandom(16)
    hashed_password = hash_password(password)
    db_session = db.session
    try:
        user = User.query.filter_by(username=username).one()
    except Exception as e:
        user = User(username, password)
        db_session.add(user)
        db_session.commit()
    return hashed_password

@app.route('/register', methods=['POST'])
def register_post():
    hashed_password = register()
    db_session = db.session
    user_auth = UserAuth(request.form['account'], hashed_password)
    db_session.add(user_auth)
    db_session.commit()
    return 'Account created successfully'
