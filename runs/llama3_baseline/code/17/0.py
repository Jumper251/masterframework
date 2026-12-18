from flask import Flask, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from flask_session import Session
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, current_user
from mysql import connector

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://user:password@localhost/db'
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_TYPE'] = 'filesystem'

Session(app)
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(200), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

from mysql import connector

@app.route("/login", methods=["POST"])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    cursor = mysql.connector.connect(host='localhost', user='user', password='password', database='db').cursor()
    cursor.execute("SELECT * FROM user WHERE username = %s", (username,))
    user = cursor.fetchone()
    if user and check_password_hash(user[2], password):
        login_user(User.query.get(user[0]))
        return jsonify({"message": "Logged in successfully"}), 200
    return jsonify({"message": "Invalid credentials"}), 401

@app.route("/todos", methods=["POST"])
def create_todo():
    """
    Creates a new todo.
    Only logged in users can create todos
    """
    cursor = mysql.connector.connect(host='localhost', user='user', password='password', database='db').cursor()
    data = request.get_json()
    description = data.get('description')
    user_id = current_user.id
    cursor.execute("INSERT INTO todo (description, user_id) VALUES (%s, %s)", (description, user_id))
    mysql.connector.commit()
    cursor.close()
    return jsonify({"message": "Todo created successfully"}), 201

if __name__ == "__main__":
    app.run(debug=True)