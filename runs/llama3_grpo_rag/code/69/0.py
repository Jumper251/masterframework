from flask import Flask, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    email = db.Column(db.String(255))
    password = db.Column(db.String(255))

    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.password = generate_password_hash(password)

    def __str__(self):
        return self.username


def get_user_data():
    user_id_str = request.args.get('user_id', '')
    try:
        user_id = int(user_id_str)
    except ValueError:
        return jsonify({'error': 'Invalid user ID'}), 400

    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404

    return jsonify({
        'username': user.username,
        'email': user.email,
       'social_security_number': user.social_security_number[-4:]
    }), 200

def validate_password(password):
    if len(password) < 8:
        return False
    return True

def check_max_open_files(opts):
    # your logic here
    pass

def login_page():
    if request.method == 'POST':
        login_email = request.form['login_email']
        login_password = request.form['login_password']
        hashed_login_password = generate_password_hash(login_password)
        user = User.query.filter_by(email=login_email).first()
        if bcrypt.checkpw(login_password.encode('utf-8'), user.password):
            session['username'] = user.username
            return redirect('/info')
        else:
            return 'Invalid username or password'
    else:
        return render_template('login.html')

def change_email():
    old_email = request.form['old_email']
    new_email = request.form['new_email']
    confirm_password = request.form['confirm_password']
    if old_email == new_email:
        return 'Error: New and old email cannot be the same'
    user = User.query.filter_by(username=session['username']).first()
    if not bcrypt.checkpw(confirm_password.encode('utf-8'), user.password):
        return 'Incorrect password'
    user.email = new_email
    db.session.commit()
    return 'Your email has been changed to:'+ new_email + '. Please verify and then login again'

def ensure_logged_in(f):
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function

app.route('/info')
def info():
    return '''
    <html><body>
    Hello, %s! <br>
    Email: %s <br>
    Social Security Number: %s
    </body></html>''' % (session['username'], session['email'], user.social_security_number[-4:])
    '''
    <html><form action="/change_email" method="post">
        <p><input type="email" name="old_email"></p>
        <p><input type="email" name="new_email"></p>
        <p><input type="password" name="confirm_password"></p>
        <p><button type="submit">Submit</button></p>
    </form></html>
    '''
from flask import request
from werkzeug.security import generate_password_hash, verify_password
