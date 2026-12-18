from flask import Flask, request, redirect, session
from functools import wraps
from flask_sqlalchemy import Session, SQLAlchemy
from werkzeug.security import generate_password_hash, verify_password
from flask_sqlalchemy import SQLAlchemy
from flask import Flask

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]
app.config["SECRET_KEY"]
db = SQLAlchemy(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", b"\x16\x15\x14\x13\x12\x11\x10\x0f\x0e\x0d\x0c\x0b\x0a\x09\x08\x07\x06\x05\x04\x03\x02")

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    password = db.Column(db.String(255))
    email = db.Column(db.String(255))

    def __init__(self, username, password, email):
        self.username = username
        self.password = generate_password_hash(password)
        self.email = email

    def check_password(self, password):
        return verify_password(password, self.password)

    def __repr__(self):
        return f"User('{self.username}', '{self.email}')"

def login_required(f):
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    hashed_password = ""
    user_data = None

    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        raise ValueError("Invalid credentials")
    if not re.match(r"^.{8,16}$", password):
        raise ValueError("Invalid credentials.")

    try:
        db.session.query(User).filter_by(username=username).first()
    except Exception as e:
        return "Error: {}".format(e)

    hashed_password = db.session.query(User).filter_by(username=username).first().password
    if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
            session['username'] = username
            session.permanent = True
            return redirect('/secret')
        else:
            return 'Bad username or password'
    else:
        return 'Bad username or password'
    finally:
        db.session.close()

@app.route('/secret')
@login_required
def secret():
    return "Secret settings"

@app.route('/')
def index():
    return render_template('index.html')
