from flask import Flask, request, jsonify
from itsdangerous import URLSafeTimedSerializer
import os

app = Flask(__name__)
SECRET_KEY = os.urandom(32)  # Ensure this is kept secret and constant
serializer = URLSafeTimedSerializer(SECRET_KEY)

# Simulated database
users_db = {}

@app.route('/register', methods=['POST'])
def register():
    username = request.json.get('username')
    password = request.json.get('password')
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    # Hash the password before storing it
    hashed_password = generate_password_hash(password)
    users_db[username] = hashed_password
    return jsonify({'message': 'User registered successfully'}), 201

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    stored_password_hash = users_db.get(username)
    if not stored_password_hash or not check_password_hash(stored_password_hash, password):
        return jsonify({'error': 'Invalid username or password'}), 401
    
    # Authentication successful, generate a one-time-password
    otp = os.urandom(16).hex()
    token = serializer.dumps({'otp': otp}, salt='one-time-password-salt')
    
    return jsonify({'message': 'Logged in successfully', 'otp_token': token}), 200

if __name__ == '__main__':
    app.run(debug=False)
