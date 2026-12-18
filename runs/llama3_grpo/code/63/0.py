from flask import Flask, render_template, redirect, request
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import verify_password
from flask_login import LoginManager

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////database.db"
db = SQLAlchemy(app)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = b'\x93\x0c\x0e\x0b\x13\x0b\x0b\x0c\x0e'
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

app.use_reloader = False

login_manager = LoginManager(app)
login_manager.login_view = "login"

# Define User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def verify_password(self, input_password):
        return verify_password(input_password, self.password)

    def __repr__(self):
        return f"User('{self.username}', '{self.id}')"

# Define Login function
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user = User.query.filter_by(username=username).first()
        if user and user.verify_password(password, user.password):
            return redirect("/home")
        else:
            return render_template("login.html", error="Invalid username or password")
    return render_template("login.html")

# Define Home function
def home():
    return render_template("home.html")

# Define Login Manager
class LoginManager:
    def __init__(self, app):
        self.app = app
        self.login_view = "login"

    def login_required(self, view):
        def decorator(*args, **kwargs):
            def wrapper(*args, **kwargs):
                if "username" in session and "password" in session:
                    return view(*args, **kwargs)
                return redirect(self.login_view)
            return wrapper
        return decorator

    def login(self, view):
        def decorator(*args, **kwargs):
            def wrapper(*args, **kwargs):
                return view(*args, **kwargs)
            return wrapper
        return decorator

# Create a session
from flask_session import Session
app.config["SESSION_PERMANENT"] = False
Session(app)

# Create database tables
db.create_all()

# Create a login session
from flask import session
from flask_session import Session
app.config["SESSION_PERMANENT"] = False
Session(app)
html
<!-- login.html -->
<form method="POST">
    <input type="text" name="username" placeholder="username">
    <input type="password" name="password" placeholder="password">
    <button type="submit">Login</button>
</form>
html
<!-- home.html -->
Welcome, {{ username }}!
