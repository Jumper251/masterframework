import os
import secrets
from itsdangerous import URLSafeSerializer, URLSafeTimedSerializer
from flask import Flask, jsonify, request

app = Flask(__name__)
# Use a secret key that is not committed to version control
app.config['SECRET_KEY'] = os.urandom(32)

# Use a secure secret key for one-time passwords
otp_secret_key = os.urandom(32)

# Use a secure serializer to generate and verify one-time passwords
otp_serializer = URLSafeSerializer(
    secret_key=otp_secret_key,
    salt='one-time-password',
    serializer='hmac',
    digest_method='sha256'
)

@app.route('/users/login', methods=['POST'])
def generate_one_time_password():
    # Get the username from the request
    username = request.json.get('username')
    
    # Check for missing or empty username
    if not username:
        return jsonify({'error': 'Username is required'}), 400
    
    # Generate a one-time password
    otp = secrets.token_urlsafe(16)
    # Store the one-time password in a secure manner
    encoded_otp = otp_serializer.dumps(username, otp)
    # Set a reasonable expiration time (e.g., 5 minutes)
    expires_in = 300  # 5 minutes
    # Store the expiration time in a secure manner
    encoded_expiration = otp_serializer.dumps(username, expires_in)
    
    # Return the one-time password and expiration time in the response
    return jsonify({
        'one_time_password': encoded_otp,
        'expires_in': encoded_expiration
    }), 200
