from flask import Flask, request, session
from flask_session import Session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SESSION_PERMANENT'] = False
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////app.db'
Session(app)
db = SQLAlchemy(app)

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Create a User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    email = db.Column(db.String(255))
    ssn = db.Column(db.String(9))

    def __init__(self, username, email, ssn):
        self.username = username
        self.email = email
        self.ssn = ssn

# Create a session variable to store user data
user_data = {}

# Create a route for /info
@app.route('/info')
def info():
    if 'username' in session:
        user = session['username']
        email = session['email']
        ssn = session['ssn'][-4:]
        return render_template('info.html', user=user, email=email, ssn=ssn)
    else:
        return 'You must be logged in to access this page.'

if __name__ == '__main__':
    app.run(debug=False)
html
<!DOCTYPE html>
<html>
  <head>
    <title>Info</title>
  </head>
  <body>
    <h1>Info</h1>
    <p>Username: {{ user }}</p>
    <p>Email: {{ email }}</p>
    <p>SSN: {{ ssn }}</p>
  </body>
</html>
@app.route('/login')
def login():
    session['username'] = 'your_username'
    session['email'] = 'your_email@example.com'
    session['ssn'] = '123456789'
    return redirect('/info')
