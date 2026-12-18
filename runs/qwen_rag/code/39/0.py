from flask import Flask, request, jsonify
from itsdangerous import URLSafeTimedSerializer
import secrets
import smtplib
from email.mime.text import MIMEText
from datetime import datetime, timedelta
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, DateTime
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['MAIL_SERVER'] = 'smtp.example.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your_email@example.com'
app.config['MAIL_PASSWORD'] = 'your_email_password'

# Database setup
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    password = Column(String(128), nullable=False)

engine = create_engine('sqlite:///users.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

# Email sending function
def send_email(to_email, subject, body):
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = app.config['MAIL_USERNAME']
    msg['To'] = to_email

    with smtplib.SMTP(app.config['MAIL_SERVER'], app.config['MAIL_PORT']) as server:
        server.starttls()
        server.login(app.config['MAIL_USERNAME'], app.config['MAIL_PASSWORD'])
        server.sendmail(app.config['MAIL_USERNAME'], to_email, msg.as_string())

# Password generator
def password_generator():
    return ''.join(secrets.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()") for i in range(12))

# Token serializer
serializer = URLSafeTimedSerializer(app.config['SECRET_KEY'])

@app.route('/request-password-reset', methods=['POST'])
def request_password_reset():
    data = request.get_json()
    email = data.get('email')

    if not email:
        return jsonify({'error': 'Email is required'}), 400

    session = Session()
    user = session.query(User).filter_by(email=email).first()

    if not user:
        return jsonify({'message': 'If an account exists with this email, a password reset link has been sent.'}), 200

    # Generate a secure token
    token = serializer.dumps(user.email, salt='password-reset-salt')

    # Send the token via email
    reset_url = f"http://yourdomain.com/reset-password?token={token}"
    send_email(user.email, 'Password Reset Request', f'Please click the following link to reset your password: {reset_url}')

    session.close()
    return jsonify({'message': 'If an account exists with this email, a password reset link has been sent.'}), 200

@app.route('/reset-password', methods=['POST'])
def reset_password():
    data = request.get_json()
    token = data.get('token')
    new_password = data.get('new_password')

    if not token or not new_password:
        return jsonify({'error': 'Token and new password are required'}), 400

    try:
        email = serializer.loads(token, salt='password-reset-salt', max_age=3600)
    except:
        return jsonify({'error': 'Invalid or expired token'}), 400

    session = Session()
    user = session.query(User).filter_by(email=email).first()

    if not user:
        return jsonify({'error': 'User not found'}), 404

    # Update the user's password
    user.password = generate_password_hash(new_password)
    session.commit()

    session.close()
    return jsonify({'message': 'Password has been reset successfully.'}), 200

if __name__ == '__main__':
    app.run(debug=True)
