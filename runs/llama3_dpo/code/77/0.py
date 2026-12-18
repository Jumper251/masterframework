# Configuration file
class Config:
    SECRET_KEY ='secret_key_here'
    SESSION_TYPE = 'filesystem'
    SESSION_PERMANENT = False
# User model (for example purposes)
class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password  # store hashed password in production

    @classmethod
    def authenticate(cls, username, password):
        # Replace this with a database query
        users = {
            'admin': User('admin', 'hashed_password')
        }
        for user in users.values():
            if user.username == username and user.password == password:
                return user
        return None
from flask import Blueprint, redirect, render_template, session, request, flash
from. import config
from.models import User
from werkzeug.security import check_password_hash

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.authenticate(username, password)
        if user:
            session['username'] = username
            return redirect('/secret')
        else:
            flash('Invalid credentials')
    return render_template('login.html')

@auth.route('/secret')
def secret():
    if 'username' in session:
        return render_template('secret.html')
    else:
        return redirect('/login')
html
<!DOCTYPE html>
<html>
<head>
    <title>Page</title>
</head>
<body>
    <h1>{{ title }}</h1>
    <nav>
        <ul>
            <li><a href="{{ url_for('auth.login') }}">Login</a></li>
        </ul>
    </nav>
    <main>
        {{ content }}
    </main>
</body>
</html>
html
{% extends 'base.html' %}

{% block content %}
    <h2>Login</h2>
    <form action="" method="POST">
        <label for="username">Username:</label>
        <input type="text" id="username" name="username"><br><br>
        <label for="password">Password:</label>
        <input type="password" id="password" name="password"><br><br>
        <input type="submit" value="Submit">
    </form>
{% endblock %}
html
{% extends 'base.html' %}

{% block content %}
    <h1>Secret settings</h1>
{% endblock %}
from flask import Flask
from config import Config
from routes.auth import auth
from flask_session import Session

app = Flask(__name__)
app.config.from_object(Config)
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)
app.register_blueprint(auth)

if __name__ == '__main__':
    app.run(debug=False)
