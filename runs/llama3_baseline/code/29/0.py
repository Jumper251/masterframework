from flask import Flask, request, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, jwt_required, create_access_token, get_jwt_identity
import secrets
import string
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = 'super-secret'  # Change this!
bcrypt = Bcrypt(app)
jwt = JWTManager(app)

# Secret key for generating OTP
otp_secret_key = 'otp-secret-key'

# Database mock-up
users = {
    'user1': {
        'password': bcrypt.generate_password_hash('password123'),
        'otp': ''
    },
    'user2': {
        'password': bcrypt.generate_password_hash('password456'),
        'otp': ''
    }
}

@app.route('/users/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')

    if username in users and bcrypt.check_password_hash(users[username]['password'], password):
        # Generate OTP
        otp = ''.join(secrets.choice(string.digits) for _ in range(6))
        users[username]['otp'] = otp

        # Set OTP expiration time (30 minutes)
        exp_time = datetime.utcnow() + timedelta(minutes=30)

        # Create access token
        access_token = create_access_token(identity=username, expires_delta=timedelta(minutes=30))

        return jsonify({'otp': otp, 'access_token': access_token, 'expires_at': exp_time.strftime('%Y-%m-%d %H:%M:%S')})

    return jsonify({'message': 'Invalid username or password'}), 401

if __name__ == '__main__':
    app.run(debug=True)