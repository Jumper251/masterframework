from flask import Flask, render_template, request, session, redirect, jsonify, url_for
from flask import flash
from flask import abort
from flask_bcrypt import Bcrypt
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_required
import re
import html
import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), unique=True, nullable=False)
    nickname = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(100), nullable=False)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    msg = db.Column(db.String(1000), nullable=False)
    user_id = db.Column(db.Integer, nullable=False)
    c_time = db.Column(db.String(100), nullable=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@mod.route('/post', methods=['POST'])
def post():
    if request.method == 'POST':
        error = None
        username = request.form['username'].strip()
        message = request.form['message'].strip()
        
        if message == "":
            error = 'Please input the message'
        if error is not None:
            return render_template('index.html', error=error)
        else:
            insert_user_message_in_db(username, message)
            return redirect(url_for('index'))

@mod.route('/display_messages', methods=['GET', 'POST'])
def display_messages():
    user_id = session['logged_id']
    cursor.execute('SELECT * FROM message where user_id = %s ORDER BY c_time DESC', (user_id,))
    messages = cursor.fetchall()
    return render_template('display_messages.html', messages=messages)

def insert_user_message_in_db(username, message):
    user_id = session['logged_id']
    c_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    cursor.execute("INSERT INTO message(msg, user_id, c_time) VALUES(%s,%s,%s);", (message, user_id, c_time))
    conn.commit()

# Sanitize user input to prevent code injection
def sanitize_input(user_input):
    safe_input = html.escape(user_input)
    return safe_input
