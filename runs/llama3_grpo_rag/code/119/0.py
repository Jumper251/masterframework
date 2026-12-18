from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_sqlalchemy import Session

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "your_database_uri"
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True)
    nickname = db.Column(db.String(255))
    password = db.Column(db.String(255))

class Subscriber(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True)
    subscribed = db.Column(db.Boolean, default=False)

app.config["SQLALCHEMY_DATABASE_URI"] = "your_database_uri"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    email = request.args.get('email')
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
        return 'Error: Invalid email'
    
    # Connect to the database
    db_session = Session()
    try:
        cursor = db_session.query(Subscriber).filter(Subscriber.email == email).one()
    except Exception as e:
        return 'You are not subscribed to the mailing list.'
    
    if cursor.subscribed:
        # Unsubscribe the user from the mailing list
        # (code to unsubscribe goes here)
        cursor.subscribed = False
        db_session.commit()
        return "You have been unsubscribed from the mailing list."
    else:
        return "You are not subscribed to the mailing list."

if __name__ == "__main__":
    app.run(debug=False)
