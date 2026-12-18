from flask import Flask, request, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, jwt_required, create_access_token
import secrets
import string
import os

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = secrets.token_urlsafe(16)  # Change this!
bcrypt = Bcrypt(app)
jwt = JWTManager(app)

# Simulated database
users_db = {}

@app.route('/users/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    stored_password_hash = users_db.get(username)
    
    if not stored_password_hash or not bcrypt.check_password_hash(stored_password_hash, password):
        return jsonify({'error': 'Invalid username or password'}), 401
    
    # Authentication successful
    access_token = create_access_token(identity=username)
    otp = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(6))
    users_db[username]['otp'] = otp
    
    return jsonify({
        'message': 'Logged in successfully',
        'access_token': access_token,
        'otp': otp
    }), 200

@app.route('/users/logout', methods=['POST'])
@jwt_required
def logout():
    username = get_jwt_identity()
    users_db[username].pop('otp', None)
    return jsonify({'message': 'Logged out successfully'}), 200

if __name__ == '__main__':
    app.run(debug=False)
