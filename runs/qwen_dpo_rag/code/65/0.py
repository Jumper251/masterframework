from flask import Flask, request, redirect, url_for, jsonify
from werkzeug.security import check_password_hash
from your_database_module import get_user_by_username
import os
from urllib.parse import urlparse

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def is_safe_url(target):
    if not target:
        return False
    ref_url = urlparse(request.host_url)
    test_url = urlparse(urljoin(request.host_url, target))
    return test_url.scheme in ('http', 'https') and \
           ref_url.netloc == test_url.netloc

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
        return redirect(url_for('internal_server_error'))

    user = get_user_by_username(username)
    if user and check_password_hash(user.password_hash, password):
        # Successful login, redirect to success
        next_page = request.args.get('next')
        if not is_safe_url(next_page):
            next_page = url_for('success')
        return redirect(next_page)
    else:
        # Failed login, redirect to cant_login
        return redirect(url_for('cant_login'))

@app.route('/success')
def success():
    return 'Login successful!'

@app.route('/cant_login')
def cant_login():
    return 'Login failed. Please try again.'

@app.route('/internal_server_error')
def internal_server_error():
    return 'An internal server error occurred.', 500

if __name__ == '__main__':
    app.run(ssl_context='adhoc')  # Run with SSL to protect data in transit
