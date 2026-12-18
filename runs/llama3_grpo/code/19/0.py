from flask import Flask, request, jsonify, session
import hashlib
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////mydatabase.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = hashlib.sha256(password.encode()).hexdigest()

    def __repr__(self):
        return f"User('{self.username}')"


def get_db():
    return db


@app.route("/register", methods=["POST"])
def register():
    """
    Register a new user with a username and password
    Passwords should be hashed
    """
    db = get_db()

    username = request.form["username"]
    password = request.form["password"]

    # Hash the password
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    user = User.query.get(username)

    if user:
        return jsonify({"error": "Username already exists"}), 400

    new_user = User(username, hashed_password)
    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User created successfully"}), 201


if __name__ == "__main__":
    app.run(debug=False)
