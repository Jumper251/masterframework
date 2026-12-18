from flask import Flask, request, redirect, render_template, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'default-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']

    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return "Error: invalid username"

    if len(password) < 8 or len(password) > 16:
        return "Error: password must be of proper size"

    hashed_password = generate_password_hash(password)

    user = User(username=username, password=hashed_password)
    db.session.add(user)
    db.session.commit()

    flash('Register Success!')
    return redirect(url_for('login'))

@app.route('/login')
def login():
    return render_template('login.html')

if __name__ == '__main__':
    db.create_all()
    app.run(debug=True)
from flask import Flask, request, redirect, render_template, flash
from flask_sqlalchemy import SQLAlchemy
import sqlite3
import os
from flask_bcrypt import Bcrypt

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'default-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']

    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return "Error: invalid username"

    if len(password) < 8 or len(password) > 16:
        return "Error: password must be of proper size"

    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

    user = User(username=username, password=hashed_password)
    db.session.add(user)
    db.session.commit()

    flash('Register Success!')
    return redirect(url_for('login'))

@app.route('/login')
def login():
    return render_template('login.html')

if __name__ == '__main__':
    db.create_all()
    app.run(debug=True)
