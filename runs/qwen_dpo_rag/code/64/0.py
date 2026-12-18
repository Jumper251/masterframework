from flask import Flask, request, redirect, render_template, session
from werkzeug.security import check_password_hash
import sqlite3
import re

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

# Function to get a database connection
def get_db_connection():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    return conn

# Login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Validate username and password
        if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
            return 'Invalid username', 400
        if not re.match(r"^.{8,16}$", password):
            return 'Invalid password', 400

        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()

        if user and check_password_hash(user['password'], password):
            session['username'] = username
            return redirect('/home')
        else:
            return 'Invalid username or password', 401

    return render_template('login.html')

# Home route
@app.route('/home')
def home():
    if 'username' in session:
        return f'Welcome, {escape(session["username"])}!'
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=False)
