from flask import Flask, request, redirect, session, escape
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, verify_password
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))
    salt = db.Column(db.String(255))

class LoginController:
    def __init__(self):
        self.db = db

    def login(self, username, password):
        user = User.query.get(username)
        if user and verify_password(password, user.password):
            session['username'] = username
            return True
        return False

    def register(self, username, password):
        salt = bcrypt.gensalt()
        hashed_password = generate_password_hash(password, salt)
        user = User(username, hashed_password, salt)
        db.session.add(user)
        db.session.commit()

    def verify_password(self, stored_hash, provided_password):
        return verify_password(provided_password, stored_hash)

    def check_password(self, password):
        return bcrypt.checkpw(password, self.salt)

    def validate_username(self, username):
        return True if len(username) >= 3 and len(username) <= 20 else False

    def validate_password(self, password):
        return True if len(password) >= 8 and len(password) <= 16 else False

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
db.init_app(app)

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    if validate_username(username) and validate_password(password):
        login_controller = LoginController()
        if login_controller.login(username, password):
            return redirect('/home')
        else:
            return 'Invalid username or password'
    else:
        return 'Invalid username or password'
