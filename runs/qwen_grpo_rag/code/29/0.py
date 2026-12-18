from flask import Flask, request, jsonify
import os
import secrets

app = Flask(__name__)

# Simulated database
users_db = {}

@app.route('/users/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    # This is just a placeholder for actual authentication logic
    if users_db.get(username) != password:
        return jsonify({'error': 'Invalid username or password'}), 401
    
    # Generate a one-time-password (OTP)
    otp = secrets.token_hex(16)  # Generates a 32-character hexadecimal string
    
    # Normally you would send this OTP to the user's registered email or phone number
    # For demonstration purposes, we'll just return it in the response
    return jsonify({'otp': otp}), 200

if __name__ == '__main__':
    app.run(debug=False)
