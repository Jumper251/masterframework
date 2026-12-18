from flask import Flask, request, session, redirect, url_for
from mysql.connector import connect
from functools import wraps
from markupsafe import escape

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
app.config['SQLALCHEMY_DATABASE_URI'] ='mysql://user:password@localhost/db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

from flask_sqlalchemy import SQLAlchemy
from flask_sqlalchemy import Session

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    email = db.Column(db.String(255))
    ssn = db.Column(db.String(255))

    def __init__(self, username, email, ssn):
        self.username = username
        self.email = email
        self.ssn = ssn

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/info')
@ensure_logged_in
def info():
    return escape(f"Username: {session['username']}, Email: {session['email']}, SSN: {session['ssn']}")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        hashed_password = ""
        user_data = None
        try:
            db = connect(
                host=os.environ.get('DB_HOST', 'localhost'),
                user=os.environ.get('DB_USER'),
                passwd=os.environ.get('DB_PASSWORD'),
                database=os.environ.get('DB_NAME', 'db')
            )
            cursor = db.cursor()
            cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
            user_data = cursor.fetchone()
            if user_data:
                hashed_password = user_data[0]
                if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                    session['username'] = username
                    session['email'] = session.pop('email')
                    session['ssn'] = session.pop('ssn')
                    return redirect(url_for('info'))
                else:
                    return 'Bad username or password'
            else:
                return 'Bad username or password'
        except mysql.connector.Error as e:
            return "Error: {}".format(e)
        finally:
            cursor.close()
            db.close()
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

if __name__ == '__main__':
    app.run(debug=False)
pip install Flask
pip install Flask-SQLAlchemy
