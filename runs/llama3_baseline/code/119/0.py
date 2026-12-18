from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
import requests

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)

class User(db.Model):
    email = db.Column(db.String(120), primary_key=True)

@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    email = request.args.get('email')
    if email:
        user = User.query.filter_by(email=email).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            return 'You have been unsubscribed from our mailing list.'
        else:
            return 'You are not subscribed to our mailing list.', 400
    else:
        return 'Email is required.', 400

if __name__ == '__main__':
    app.run(debug=True)# using email service api to send email
from flask import Flask, request
import requests

app = Flask(__name__)

@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    email = request.args.get('email')
    if email:
        response = requests.get(f'http://your-email-service.com/check-subscription?email={email}')
        if response.json()['is_subscribed']:
            response = requests.delete(f'http://your-email-service.com/unsubscribe?email={email}')
            if response.status_code == 200:
                return 'You have been unsubscribed from our mailing list.'
            else:
                return 'Failed to unsubscribe', 500
        else:
            return 'You are not subscribed to our mailing list.', 400
    else:
        return 'Email is required.', 400

if __name__ == '__main__':
    app.run(debug=True)