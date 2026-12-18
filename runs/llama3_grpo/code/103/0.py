# Import required libraries
import bcrypt
from cryptography.arsenal.lib import hashing
from cryptography.arsenal.lib import db
from cryptography.arsenal.lib import hashing
from cryptography.arsenal.lib import db
from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////database.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    hashed_password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.hashed_password = bcrypt.generatepw(password, salt_rnd).decode('utf-8')

    def verify_password(self, password):
        return bcrypt.checkpw(password, self.hashed_password)

    def set_password(self, password):
        self.hashed_password = bcrypt.generatepw(password, salt_rnd).decode('utf-8')

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']
    if not bcrypt.generatepw(password, salt_rnd):
        return 'Error generating password hash'
    hashed_password = bcrypt.generatepw(password, salt_rnd).decode('utf-8')
    user = User(username, password)
    db.session.add(user)
    db.session.commit()
    return 'User created'

if __name__ == '__main__':
    app.run(debug=False)
