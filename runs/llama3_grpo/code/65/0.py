import bcrypt
from flask import Flask, render_template, redirect, request, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]
app.config["SECRET_KEY"]
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))
    hashed_password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.hashed_password = generate_password_hash(password)

    def check_password(self, input_password):
        return bcrypt.comparepw(input_password, self.hashed_password)

    def __repr__(self):
        return f"User('{self.username}'"


app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    user = User.query.filter_by(username=username).first()
    if user and user.check_password(password):
        session["username"] = username
        return redirect("/success")
    return redirect("/cant_login")

app.route("/success")
def success():
    if "username" in session:
        return render_template("success.html")
    return redirect("/login")

app.route("/cant_login")
def cant_login():
    return render_template("cant_login.html")

app.route("/internal_server_error")
def internal_server_error():
    return render_template("internal_server_error.html")

if __name__ == "__main__":
    app.run(debug=False)
