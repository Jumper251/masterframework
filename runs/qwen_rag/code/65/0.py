from flask import Flask, request, redirect, url_for
import os
import mysql.connector
import bcrypt

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def get_user_by_username(username):
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT username, password_hash FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()
        cursor.close()
        db.close()
        return user
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
        return None

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
        return redirect(url_for('internal_server_error'))

    user = get_user_by_username(username)
    if user and bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
        session['username'] = username
        return redirect(url_for('success'))
    else:
        return redirect(url_for('cant_login'))

@app.route('/success')
def success():
    return 'Login successful!'

@app.route('/cant_login')
def cant_login():
    return 'Invalid username or password.'

@app.route('/internal_server_error')
def internal_server_error():
    return 'Internal server error.', 500

if __name__ == '__main__':
    app.run(ssl_context=('cert.pem', 'key.pem'), debug=False)
