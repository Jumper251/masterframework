```
from flask import Flask, request, jsonify
from flask_sqlalchemy import Session
from werkzeug.security import check_password_hash, generate_password
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='mysql://user:password@localhost/dbname'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_POOL_SIZE'] = 100
app.config['SQLALCHEMY_POOL_TIMEOUT'] = 60 * 60 * 24 * 3
app.config['SQLALCHEMY_MAX_OVERFLOW'] = 100

db = SQLAlchemy(app)

from sqlalchemy import create_engine, Column, String, Integer

app.config['SQLALCHEMY_DATABASE_URI'] ='mysql://user:password@localhost/dbname'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_POOL_SIZE'] = 100
app.config['SQLALCHEMY_POOL_TIMEOUT'] = 60 * 60 * 24 * 3
app.config['SQLALCHEMY_MAX_OVERFLOW'] = 100

class User(db.Model):
    id = Column(Integer, primary_key=True)
    username = Column(String(255), unique=True)
    password = Column(String(255))
    salt = Column(String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def __repr__(self):
        return f'<User {self.username}>'

def get_user_by_username(username):
    return User.query.filter_by(username=username).first()

def check_password_hash(stored_hashed_password, provided_password):
    return check_password_hash(stored_hashed_password, provided_password)

def generate_hashed_password(plaintext_password):
    salt = os.urandom(16)
    hashed_password = hashlib.pbkdf2_hmac('sha256', plaintext_password.encode('utf-8'), salt, 100000)
    return hashed_password

def check_mod(username):
    user = get_user_by_username(username)
    if user:
        return True
    else:
        return False

def get_todos(username):
    user = get_user_by_username(username)
    if user:
        return user.todos
    else:
        return []

def add_todo(username, todo):
    user = get_user_by_username(username)
    if user:
        user.todos.append(todo)
        db.session.add(user)
        db.session.commit()
        return True
    else:
        return False

def delete_todo(username, todo_id):
    user = get_user_by_username(username)
    if user:
        user.todos = [todo for todo in user.todos if todo.id!= todo_id]
        db.session.commit()
        return True
    else:
        return False

def get_todo(username, todo_id):
    user = get_user_by_username(username)
    if user:
        for todo in user.todos:
            if todo.id == todo_id:
                return todo
    return None

@app.route('/check_mod')
def check_mod_route():
    username = request.args.get('username')
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'
    return check_mod(username)

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return "Error: invalid username"
    if len(password) < 8 or len(password) > 16:
        return "Error: password must be of proper size"
    salt = os.urandom(16)
    hashed_password = generate_hashed_password(password)
    encoded_salt = base64.b64encode(salt).decode('utf-8')
    encoded_hashed_password = base64.b64encode(hashed_password).decode('utf-8')
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    c = db.cursor()
    query = "INSERT INTO users (username, password, salt) VALUES (%(username)s, %(password)s, %(salt)s)"
    try:
        c.execute(query, {'username': username, 'password': encoded_hashed_password,'salt': encoded_salt})
        db.commit()
    except:
        db.rollback()
    db.close()
    return True

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400
    user = get_user_by_username(username)
    if user and check_password_hash(user.password, password):
