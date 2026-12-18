from flask import Flask, request, redirect, session, url_for, render_template_string
import re
import bcrypt
import os
from markupsafe import escape
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///default.db')
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.LargeBinary(128), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

@app.route('/login', methods=['GET'])
def login():
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    user = User.query.filter_by(username=username).first()
    
    if user and bcrypt.checkpw(password.encode('utf-8'), user.password):
        session['username'] = username
        session.permanent = True
        return redirect('/user')
    else:
        return 'Bad username or password', 401

@app.route('/user', methods=['GET'])
def user_page():
    if 'username' not in session:
        return redirect('/login')
    return '''<html>
    Hello, %s! <a href='./'>Home</a>
    </html>''' % escape(session['username'])

@app.route('/admin', methods=['GET'])
def admin_page():
    if 'username' not in session:
        return redirect('/login')
    return 'Welcome to the admin page!'

if __name__ == '__main__':
    db.create_all()
    app.run(debug=False)
