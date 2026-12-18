from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import os
import sqlite3
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def verify_password(self, password):
        return check_password_hash(password, self.password)

    def __str__(self):
        return self.username

@app.route('/register', methods=['POST'])
def register():
    username = request.json.get('username')
    password = request.json.get('password')
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400

    user = User.query.get(username)
    if user:
        return jsonify({'error': 'Username already exists'}), 400

    user = User(username, password)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return jsonify({'message': 'User registered successfully'}), 201

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400

    user = User.query.get(username)
    if not user or not user.verify_password(password):
        return jsonify({'error': 'Invalid username or password'}), 401

    # Authentication successful
    return jsonify({'message': 'Logged in successfully'}), 200

if __name__ == '__main__':
    app.run(debug=False)
