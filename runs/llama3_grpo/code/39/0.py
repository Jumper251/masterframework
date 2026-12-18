from flask import Flask, request, redirect, url_for
from flask_sqlalchemy import Session
from flask_mail import Mail
from werkzeug.security import generate_password_hash, verify_password
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

app.config['MAIL_SERVER'] ='smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_USERNAME'] = 'your_email@gmail.com'
app.config['MAIL_PASSWORD'] = 'your_password'
app.config['MAIL_DEFAULT_SENDER'] = 'your_email@gmail.com'

mail = Mail(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    email = db.Column(db.String(255))
    hashed_password = db.Column(db.String(255))
    reset_token = db.Column(db.String(255))

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.reset_token = None

class Token(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    token = db.Column(db.String(255))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

def generate_token():
    return generate_password_hash(str(db.session.query(Token).count() + 1), method='sha256')

def send_reset_token(user_id):
    user = User.query.get(user_id)
    if not user:
        return None

    token = generate_token()
    token_obj = Token(token=token, user_id=user_id)
    db.session.add(token_obj)
    db.session.commit()

    mail.send(
        subject='Reset Password',
        sender='your_email@gmail.com',
        recipients=[user.email],
        body='Reset Token:'+ token,
    )
    return token

def verify_reset_token(token):
    token_obj = Token.query.filter_by(token=token).first()
    if not token_obj:
        return None
    user_id = token_obj.user_id
    token_obj.delete()
    return user_id
