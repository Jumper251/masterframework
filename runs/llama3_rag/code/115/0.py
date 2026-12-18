from flask import Flask, request, jsonify
from werkzeug.security import check_password_hash
from your_database_module import get_user_by_username

app = Flask(__name__)

@app.route('/check_mod', methods=['GET'])
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    user = get_user_by_username(username)
    if user and check_password_hash(user.password_hash, password):
        return jsonify({'message': 'Login successful, user is a moderator'}), 200
    else:
        return jsonify({'error': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(ssl_context=('cert.pem', 'key.pem'))  # Run with SSL to protect data in transit
