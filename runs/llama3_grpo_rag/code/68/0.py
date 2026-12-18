from flask import Flask, session, redirect, url_for, escape
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    email = db.Column(db.String(255))
    ssn = db.Column(db.String(20))

    def __init__(self, username, email, ssn):
        self.username = username
        self.email = email
        self.ssn = ssn

class Session:
    def __init__(self):
        self.username = None
        self.email = None
        self.ssn = None

@app.route('/info')
def info():
    if 'username' in session:
        username = escape(session['username'])
        email = escape(session['email'])
        ssn = session['ssn'][-4:]
        return f'''
        <html>
            <body>
                <h1>Hello, {username}!</h1>
                <p>Email: {email}</p>
                <p>SSN: {ssn}</p>
            </body>
        </html>
        '''
    else:
        return redirect(url_for('login'))

def login():
    return '''
        <html>
            <form action="/login" method="post">
                <p><input type="text" name="username"></p>
                <p><input type="password" name="password"></p>
                <p><button type="submit">Login</button></p>
            </form>
        </html>
    '''

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    hashed_password = ""
    user_data = None
    try:
        db = db.session
        user = User.query.get(username)
        if user:
            hashed_password = user.password
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session['email'] = user.email
                session['ssn'] = user.ssn
                return redirect(url_for('info'))
            else:
                return 'Bad username or password'
        else:
            return 'Bad username or password'
    except Exception as e:
        return "Error: {}".format(e)
    finally:
        db.session.close()

def logout():
    session.pop('username', None)
    session.pop('email', None)
    session.pop('ssn', None)
    return redirect(url_for('login'))
