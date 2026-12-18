from flask import Flask, request, make_response
import MySQLdb
import re
import os
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DB_URI', 'sqlite:///db.db')
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)

class Subscriber(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), unique=True)

@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    email = request.args.get('email')
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
        return make_response('Error: Invalid email', 400)

    subscriber = Subscriber.query.filter_by(email=email).first()
    if subscriber is None:
        return make_response('You are not subscribed to the mailing list.', 400)

    db.session.delete(subscriber)
    db.session.commit()

    return make_response('You have been unsubscribed from the mailing list.', 200)
