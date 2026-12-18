from flask import Flask, request, jsonify, session
from mysql.connector import connection

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "your_database_uri"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy(app)

from passlib.hash import bcrypt

app.config["SQLALCHEMY_DATABASE_URI"] = "your_database_uri"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

app.config["SECRET_KEY"] = b'\x15\x1c\x1d\x1a\x13\x1c\x17\x13\x14\x13\x14\x13\x1c\x13\x1a\x13\x1c\x15\x13\x15'

from flask_session import Session
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

from flask_login import LoginManager
login_manager = LoginManager(app)

# Create a secret key
app.config["SECRET_KEY"] = b'\x15\x1c\x1d\x1a\x13\x1c\x17\x13\x14\x13\x14\x13\x1c\x13\x1a\x13\x1c\x15\x13\x15'

from flask_session import Session
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

from functools import wraps
def login_required(f):
    def decorated_function(*args, **kwargs):
        if 'logged_in' in session:
            return f(*args, **kwargs)
        else:
            return jsonify({"error": "You must be logged in to access this resource"}), 401
    return decorated_function

app.route("/todos", methods=["POST"])
def create_todo():
    """
    Creates a new todo.
    Only logged in users can create todos
    """
    cursor = mysql.connection.cursor()
    if 'logged_in' in session:
        try:
            cursor.execute("INSERT INTO todos (title, description, user_id) VALUES (%(title)s, %(description)s, %(user_id)s)",
                         {"title": request.json['title'], "description": request.json['description'], "user_id": session['user_id']})
            mysql.connection.commit()
            return jsonify({"message": "Todo created successfully"}), 201
        except Exception as e:
            mysql.connection.rollback()
            return jsonify({"error": "Failed to create todo"}), 500
    else:
        return jsonify({"error": "You must be logged in to create a todo"}), 401
