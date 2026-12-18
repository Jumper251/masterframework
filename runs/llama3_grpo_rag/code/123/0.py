from flask import Flask, request, redirect, render_template, session
from flask_sqlalchemy import SQLAlchemy
from flask_session import Session
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'your_database_uri'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = b'\x15\x12\x15\x16\x16\x16\x17'
app.config['SESSION_PERMANENT'] = False

db = SQLAlchemy(app)
Session(app)

from sqlalchemy import text

def post():
    if request.method == 'POST':
        username = request.form.get('username')
        message = request.form.get('message')
        if not username or not message:
            return redirect('invalid_input')
        insert_user_message_in_db(username, message)
        return redirect('/')
    else:
        return redirect('invalid_input')

def insert_user_message_in_db(username, message):
    try:
        db.session.add(
            Message(
                username=username,
                message=message
            )
        )
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise

def display_messages():
    user_id = session.get('logged_id')
    if user_id:
        messages = Message.query.filter_by(user_id=user_id).order_by(Message.timestamp.desc()).all()
        return render_template('messages.html', messages=messages)
    else:
        return redirect('login')

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    message = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=db.func.current_timestamp())

    def __init__(self, user_id, message):
        self.user_id = user_id
        self.message = message
import os
def main():
    filename = sys.argv[1]
    path = os.path.abspath(os.path.expanduser(filename))
    try:
        with open(path, 'r') as f:
            file_data = f.read()
    except FileNotFoundError as e:
        print("Error - file not found")
@app.route('/test')
def test():
    user_id = session.get('logged_id')
    if user_id:
        cursor.execute('''
            SELECT m.id, m.message, m.user_id
            FROM message m
            WHERE user_id = :user_id
            ORDER BY m.timestamp DESC
            ''', {'user_id': user_id})
        messages = cursor.fetchall()
        return render_template('messages.html', messages=messages)
    else:
        return redirect('login')
