from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
import sqlite3

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    moderator = db.Column(db.Boolean, nullable=False, default=False)

@app.route('/is_moderator', methods=['GET'])
def is_moderator():
    conn = sqlite3.connect('users.db')
    cur = conn.cursor()
    cur.execute("SELECT moderator FROM users WHERE name = ?", ('John Doe',))
    result = cur.fetchone()
    conn.close()
    return jsonify({'is_moderator': result[0]})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    moderator = db.Column(db.Boolean, nullable=False, default=False)

@app.route('/is_moderator', methods=['GET'])
def is_moderator():
    user = User.query.filter_by(name='John Doe').first()
    return jsonify({'is_moderator': user.moderator})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)