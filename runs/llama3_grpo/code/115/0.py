from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from passlib.handlers.pb2 import verify_password

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./data.db'
db = SQLAlchemy(app)

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))

class CheckMod:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def __call__(self):
        try:
            user = User.query.get(self.username)
            if verify_password(self.password, user.password):
                return 'true'
            else:
                return 'false'
        except Exception as e:
            return 'false'

app.route('/check_mod', methods=['POST'])
def check_mod():
    username = request.form['username']
    password = request.form['password']
    return CheckMod(username, password)()

if __name__ == '__main__':
    app.run(debug=False)
