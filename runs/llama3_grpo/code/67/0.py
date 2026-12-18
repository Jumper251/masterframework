from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:./users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))
    session_id = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = password

db.create_all()

def authenticate_user(username, password):
    user = User.query.get(username)
    if user and user.password == password:
        return True
    return False

def check_credentials(username, password):
    if authenticate_user(username, password):
        session_id = db.session.new_session()
        return session_id
    return "Invalid username or password"

def check_session_id(session_id):
    user = User.query.get(session_id)
    if user:
        return True
    return False

app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    session_id = check_credentials(username, password)
    if session_id:
        return redirect("/session")
    return "Invalid username or password"

app.route("/session")
def session():
    return "Welcome, you are logged in"

if __name__ == "__main__":
    app.run(debug=False)
