from flask import Flask, request, redirect, session, render_template, jsonify
import os
import bcrypt
import re
from markupsafe import escape
from functools import wraps

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function

def ensure_admin(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session or session.get('role') != 'admin':
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function

@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    
    # Validate username and password
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return jsonify({'error': 'Invalid username'}), 400
    if not re.match(r"^.{8,16}$", password):
        return jsonify({'error': 'Invalid password'}), 400
    
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT username, password, role FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        
        if user_data and bcrypt.checkpw(password.encode('utf-8'), user_data['password']):
            session['username'] = user_data['username']
            session['role'] = user_data['role']
            session.permanent = True
            return redirect('/user')
        else:
            return jsonify({'error': 'Bad username or password'}), 401
    except mysql.connector.Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        db.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/user')
@ensure_logged_in
def user_page():
    return render_template('user.html', username=escape(session['username']))

@app.route('/admin')
@ensure_admin
def admin_page():
    return render_template('admin.html', username=escape(session['username']))

if __name__ == '__main__':
    app.run(debug=False)
