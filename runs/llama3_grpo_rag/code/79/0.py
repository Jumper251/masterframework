from flask import Flask, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, verify_password
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////var/www/database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Define a User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))
    is_admin = db.Column(db.Boolean)

    def __init__(self, username, password, is_admin=False):
        self.username = username
        self.password = generate_password_hash(password)
        self.is_admin = is_admin

# Define a LoginManager
login_manager = LoginManager(app)

# Define a login form
from flask_wtf import Form
from wtforms import Form, BooleanField, StringField, PasswordField
class LoginForm(Form):
    username = StringField("Username")
    password = PasswordField("Password")

# Define the login page
@app.route('/login', methods=['GET'])
def login():
    form = LoginForm()
    return render_template('login.html', form=form)

# Define the do_login function
@app.route('/login', methods=['POST'])
def do_login():
    form = LoginForm()
    if form.validate_on_submit():
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and verify_password(password, user.password):
            if user.is_admin:
                session['username'] = username
                return redirect('/admin_page')
            else:
                return "You are not an admin."
        else:
            return "Invalid username or password."
    else:
        return "Invalid form data."
