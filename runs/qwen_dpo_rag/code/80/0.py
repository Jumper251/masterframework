from flask import Flask, request, redirect, url_for, render_template, session, escape, abort
from werkzeug.security import generate_password_hash, check_password_hash
import os
import hashlib
import hmac
import secrets
from urllib.parse import urlparse
import mysql.connector

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', os.urandom(24))

# Secure login page (GET request)
@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

# Secure login processing (POST request)
@app.route('/login', methods=['POST'])
def do_login():
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
        return 'Invalid credentials', 400

    # Validate username length
    if len(username) < 3 or len(username) > 20:
        return 'Invalid username', 400

    # Validate password length
    if len(password) < 8 or len(password) > 16:
        return 'Invalid password', 400

    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(prepared=True)
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data and check_password_hash(user_data[0], password):
            session['username'] = escape(username)
            session.permanent = True
            return redirect(url_for('home'))
        else:
            return 'Bad username or password', 401
    except mysql.connector.Error as e:
        return "Error: {}".format(e), 500
    finally:
        cursor.close()
        db.close()

# Secure index page (GET request)
@app.route('/', methods=['GET'])
def index():
    if 'username' in session:
        return redirect(url_for('home'))
    return render_template('index.html')

# Secure user page (GET request)
@app.route('/user')
def user_page():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('user.html', username=escape(session['username']))

# Secure admin page (GET request)
@app.route('/admin')
def admin_page():
    if 'username' not in session or session.get('role') != 'admin':
        abort(403)
    return render_template('admin.html', username=escape(session['username']))

if __name__ == '__main__':
    app.run(debug=False)
