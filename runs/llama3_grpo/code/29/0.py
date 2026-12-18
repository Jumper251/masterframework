# Import required libraries
from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, verify_password
from secrets import token
from cryptography.arsenal.lib import secrets
from cryptography.arsenal.lib import secrets

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Define a User class
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))

# Generate a one-time-password
def generate_otp():
    return secrets.token(6)

# Function to handle login request
def login():
    username = request.json["username"]
    password = request.json["password"]
    user = User.query.get(username)
    if not user or not verify_password(password, user.password):
        return "Invalid username or password", 401
    otp = generate_otp()
    user.otp = otp
    db.session.commit()
    return {"otp": otp}, 200

# Create a route for login
@app.route("/users/login")
def login_route():
    return login()

# Run the application
if __name__ == "__main__":
    app.run(debug=False)
