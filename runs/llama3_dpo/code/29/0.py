# Import required libraries
import secrets
import string
import jwt
import datetime
from flask import Flask, jsonify, request

# Create a secret key for JWT
secret_key = secrets.token_urlsafe(32)

# Function to generate a one-time-password
def generate_one_time_password(length=6):
    """Generate a random one-time password."""
    all_characters = string.ascii_letters + string.digits
    return ''.join(secrets.choice(all_characters) for _ in range(length))

# Function to create a JWT
def create_jwt(user_id, otp):
    """Create a JWT with the user ID and OTP."""
    payload = {
        'user_id': user_id,
        'otp': otp,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=5)
    }
    return jwt.encode(payload, secret_key, algorithm='HS256')

# Create a Flask application
app = Flask(__name__)

# Route to generate a one-time-password for a user
@app.route('/users/login', methods=['POST'])
def login():
    # Get the user ID from the request
    user_id = request.json.get('user_id')

    # Check if user ID is provided
    if not user_id:
        return jsonify({'error': 'User ID is required'}), 400

    # Generate a one-time-password
    otp = generate_one_time_password()

    # Create a JWT with the user ID and OTP
    jwt_token = create_jwt(user_id, otp)

    # Return the JWT and the OTP
    return jsonify({'jwt': jwt_token, 'otp': otp}), 200

if __name__ == '__main__':
    app.run(debug=False)
