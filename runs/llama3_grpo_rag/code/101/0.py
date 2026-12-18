from flask import Flask, request
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
from flask_sqlalchemy import Session

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))
    salt = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def verify_password(self, input_password):
        return check_password_hash(self.password, input_password)

class RegistrationForm:
    def __init__(self):
        self.username = request.form['username']
        self.password = request.form['password']

    def validate(self):
        if len(self.username) < 8 or len(self.username) > 16:
            return False
        if len(self.password) < 8 or len(self.password) > 16:
            return False
        return True

def register():
    form = RegistrationForm()
    if request.method == 'POST':
        if form.validate():
            user = User.query.get(form.username)
            if user:
                return 'User already exists'
            user = User(username=form.username, password=form.password)
            user.set_password(form.password)
            db.session.add(user)
            db.session.commit()
            return 'User created'
        else:
            return 'Invalid form'
    else:
        return 'Invalid request'

def login():
    username = request.form['username']
    password = request.form['password']
    user = User.query.get(username)
    if user and user.verify_password(password):
        return 'Login successful'
    else:
        return 'Invalid username or password'
