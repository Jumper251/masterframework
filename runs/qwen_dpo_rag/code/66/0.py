from flask import Flask, request, redirect, url_for, flash
import os
import bcrypt
from mysql.connector import connect, Error
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def get_db_connection():
    return connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        password=os.environ.get('DB_PASSWORD'),
        database=os.environ.get('DB_NAME', 'db')
    )

@app.route('/login', methods=['GET'])
def login():
    return '''
        <html>
            <form action="/login" method="post">
                <p><input type="text" name="username" placeholder="Username"></p>
                <p><input type="password" name="password" placeholder="Password"></p>
                <p><button type="submit">Login</button></p>
            </form>
        </html>
    '''

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form.get('username')
    password = request.form.get('password')

    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        flash('Invalid username.')
        return redirect(url_for('login'))

    # Validate password
    if not re.match(r"^.{8,16}$", password):
        flash('Invalid password.')
        return redirect(url_for('login'))

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT password_hash FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()

        if user_data and bcrypt.checkpw(password.encode('utf-8'), user_data['password_hash']):
            session['username'] = escape(username)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials.')
            return redirect(url_for('login'))
    except Error as e:
        flash('An error occurred. Please try again later.')
        return redirect(url_for('login'))
    finally:
        cursor.close()
        conn.close()

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    return f'''
        <html>
            <h1>Welcome, {escape(session["username"])}!</h1>
            <a href="/logout">Logout</a>
        </html>
    '''

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(ssl_context=('cert.pem', 'key.pem'))  # Run with SSL to protect data in transit
