import secrets
import string
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///password_reset.db'
db = SQLAlchemy(app)

class PasswordResetRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    token = db.Column(db.String(32), unique=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    user = db.relationship('User', backref='reset_tokens')

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), unique=True)
    reset_tokens = db.relationship('PasswordResetRequest', backref='user')

def generate_reset_token():
    """Generate a cryptographically secure random token."""
    return secrets.token_hex(32)

def send_password_reset_email(user_email, reset_token):
    """Send a password reset email to the user."""
    msg = MIMEMultipart()
    msg['From'] = 'your-email@gmail.com'
    msg['To'] = user_email
    msg['Subject'] = 'Password Reset Request'

    body = f'To reset your password, follow this link: <a href="http://example.com/reset?token={reset_token}">Reset Password</a>'
    msg.attach(MIMEText(body, 'html'))

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(msg['From'], 'your-password')
    server.sendmail(msg['From'], msg['To'], msg.as_string())
    server.quit()

@app.route('/password-reset', methods=['POST'])
def password_reset():
    """Generate a password reset token and send it via email."""
    user_email = request.json['email']
    user = User.query.filter_by(email=user_email).first()
    if user:
        reset_token = generate_reset_token()
        password_reset_request = PasswordResetRequest(token=reset_token, user=user)
        db.session.add(password_reset_request)
        db.session.commit()
        send_password_reset_email(user_email, reset_token)
        return jsonify({'message': 'Password reset token sent successfully'}), 200
    else:
        return jsonify({'message': 'User not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)
