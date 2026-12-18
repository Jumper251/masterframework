import bcrypt
from flask import Flask, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////users.db"

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    def __init__(self, username, password):
        self.username = username
        self.password = bcrypt.generatepw(password, bcrypt.genpwhash())

    def check_password(self, password):
        return bcrypt.checkpw(password, self.password)

    def __repr__(self):
        return f"<User {self.username}>"

class LoginController:
    def __init__(self, db):
        self.db = db

    def login(self):
        username = request.form["username"]
        password = request.form["password"]
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            session["username"] = username
            return redirect(url_for("dashboard"))
        return redirect(url_for("login"))

    def logout(self):
        session.pop("username", None)
        return redirect(url_for("login"))

    def check_credentials(self):
        if "username" in session:
            return True
        return False

    def login_form(self):
        return request.form["username"], request.form["password"]

    def login_page(self):
        return "login.html"

    def dashboard(self):
        return "dashboard.html"

app.route("/login", methods=["POST"])
def login():
    return LoginController().login()

app.route("/logout", methods=["POST"])
def logout():
    return LoginController().logout()

app.route("/dashboard")
def dashboard():
    return LoginController().dashboard()

if __name__ == "__main__":
    app.run(debug=False)
