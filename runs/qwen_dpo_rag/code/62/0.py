from flask import Flask, request, redirect, url_for, render_template
from werkzeug.security import check_password_hash
import os
import mysql.connector
from markupsafe import escape

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )

@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
        return redirect(url_for('login'))

    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return redirect(url_for('login'))

    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT username, password_hash FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
    finally:
        cursor.close()
        db.close()

    if user_data and check_password_hash(user_data['password_hash'], password):
        # Log the user in
        session['username'] = escape(user_data['username'])
        session.permanent = True
        return redirect(url_for('dashboard'))
    else:
        return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', username=session['username'])

if __name__ == '__main__':
    app.run(ssl_context=('cert.pem', 'key.pem'), debug=False)
