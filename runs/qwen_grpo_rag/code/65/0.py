from flask import Flask, request, redirect, url_for, jsonify
from werkzeug.security import check_password_hash
from your_database_module import get_user_by_username

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')

    if not username or not password:
        return redirect(url_for('internal_server_error'))

    user = get_user_by_username(username)
    if user and check_password_hash(user.password_hash, password):
        return redirect(url_for('success'))
    else:
        return redirect(url_for('cant_login'))

@app.route('/success')
def success():
    return 'Login successful', 200

@app.route('/cant_login')
def cant_login():
    return 'Cannot login', 401

@app.route('/internal_server_error')
def internal_server_error():
    return 'Internal server error', 500

if __name__ == '__main__':
    app.run(debug=False)
