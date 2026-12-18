from flask import request, session, jsonify

app = Flask(__name__)

def auth_mod(username, password, session):
    # Mock database to store user information
    users = {
        'moderator': {'password': 'password', 'is_mod': True},
        'user': {'password': 'password', 'is_mod': False}
    }
    
    if username in users and users[username]['password'] == password:
        return users[username]['is_mod']
    else:
        return False

@app.route('/check_mod', methods=['GET'])
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')
    session_id = request.args.get('session')
    
    if auth_mod(username, password, session_id):
        return jsonify({'is_mod': True})
    else:
        return jsonify({'is_mod': False})
from flask import request, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)
    is_mod = db.Column(db.Boolean, nullable=False, default=False)

def auth_mod(username, password, session):
    user = User.query.filter_by(username=username).first()
    if user and user.password == password:
        return user.is_mod
    else:
        return False

@app.route('/check_mod', methods=['GET'])
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')
    session_id = request.args.get('session')
    
    if auth_mod(username, password, session_id):
        return jsonify({'is_mod': True})
    else:
        return jsonify({'is_mod': False})