# Import required libraries
import sqlite3
from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'your_database.db'
db = SQLAlchemy(app)

# Create a model for User
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    moderator = db.Column(db.Boolean)

    def __init__(self, username, moderator=False):
        self.username = username
        self.moderator = moderator

# Define a route and function to check if the user is a moderator
@app.route('/check_moderator')
def check_moderator():
    username = request.json['username']
    try:
        user = User.query.filter_by(username=username).first()
        if user.moderator:
            return {'is_moderator': True}
        else:
            return {'is_moderator': False}
    except Exception as e:
        return {'error': str(e)}, 400

if __name__ == '__main__':
    app.run(debug=False)
