from flask import Blueprint, request, jsonify
from flask_mail import Mail, Message
from argon2 import PasswordHasher
import uuid
import secrets
from your_app import app, mail

# Create a new password reset blueprint
password_reset = Blueprint('password_reset', __name__)

# Create a new Argon2 password hasher
hasher = PasswordHasher()

# Generate a random password reset token
def generate_token():
    return secrets.token_urlsafe(32)

# Send a password reset email
def send_reset_email(user_email, token):
    msg = Message(
        'Password Reset Request',
        sender='your_email@example.com',
        recipients=[user_email]
    )
    msg.body = (
        'Click this link to reset your password: <br>'
        '<a href="{{ url_for(\'password_reset.reset_password\', token=\'' + token + '\') }}">Reset Password</a>'
    )
    mail.send(msg)

# Password reset endpoint
@password_reset.route('/password-reset', methods=['POST'])
def password_reset_endpoint():
    # Get the email from the request
    email = request.json.get('email')

    # Check if the email is valid
    if not email or not validate_email(email):
        return jsonify({'error': 'Invalid email'}), 400

    # Generate a new password reset token
    token = generate_token()

    # Store the token in the database (e.g. user model)
    # For this example, we'll use a simple in-memory store
    user = {'email': email, 'token': token}

    # Send the password reset email
    send_reset_email(email, token)

    return jsonify({'message': 'Password reset email sent'}), 200
