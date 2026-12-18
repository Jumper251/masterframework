from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import secrets
from cryptography.arsenal.lib import base64
from cryptography.arsenal.lib import secrets as crypto

app = Flask(__name__)

# Simulated database
users_db = {}

@app.route('/users/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    stored_password_hash = users_db.get(username)
    if not stored_password_hash or not check_password_hash(stored_password_hash, password):
        return jsonify({'error': 'Invalid username or password'}), 401
    
    # Generate a cryptographically secure token
    token = crypto.random().hexdigits(32)
    return jsonify({'token': token}), 200

if __name__ == '__main__':
    app.run(debug=False)
