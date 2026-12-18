from flask import Flask, request, redirect, url_for, render_template
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash
import re
from datetime import datetime
from flask_bcrypt import Bcrypt

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///messages.db'
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

def insert_user_message_in_db(username, message):
    msg = Message(username=username, message=message)
    db.session.add(msg)
    db.session.commit()

@app.route('/post', methods=['POST'])
def post():
    username = request.form['username']
    message = request.form['message']

    insert_user_message_in_db(username, message)
    
    return redirect(url_for('index'))

@app.route('/', methods=['GET'])
def index():
    messages = Message.query.all()
    return render_template('index.html', messages=messages)

if __name__ == '__main__':
    db.create_all()
    app.run(debug=False)
