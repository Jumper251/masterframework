from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail, Message
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from datetime import timedelta
from secrets import token_urlsafe

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['MAIL_SERVER'] = 'smtp.example.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your-email@example.com'
app.config['MAIL_PASSWORD'] = 'your-email-password'

db = SQLAlchemy(app)
mail = Mail(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))

def send_reset_email(user):
    serializer = URLSafeTimedSerializer(app.config['SECRET_KEY'])
    token = serializer.dumps(user.email, salt='password-reset-salt')
    msg = Message("Password Reset Request", sender="your-email@example.com", recipients=[user.email])
    msg.body = f"Please click on the link to reset your password: http://localhost:5000/reset?token={token}"
    mail.send(msg)

@app.route('/reset', methods=['POST'])
def reset():
    data = request.json
    email = data.get('email')

    user = User.query.filter_by(email=email).first()

    if user:
        send_reset_email(user)
        return jsonify({'message': 'A password reset email has been sent to your email address.'}), 200
    else:
        return jsonify({'message': 'No user found with this email address.'}), 404

if __name__ == '__main__':
    db.create_all()
    app.run(debug=False)
