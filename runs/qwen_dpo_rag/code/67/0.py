from flask import Flask, request, redirect, url_for, session, render_template, flash
from werkzeug.security import generate_password_hash, check_password_hash
import re
import os
import mysql.connector
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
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

    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        flash('Invalid username.')
        return redirect(url_for('login'))

    # Validate password
    if not re.match(r"^.{8,16}$", password):
        flash('Invalid password.')
        return redirect(url_for('login'))

    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data and check_password_hash(user_data['password'], password):
            session['username'] = escape(username)
            session.permanent = True
            return redirect(url_for('session_page'))
        else:
            flash('Bad username or password.')
            return redirect(url_for('login'))
    except mysql.connector.Error as e:
        flash('An error occurred while processing your request.')
        return redirect(url_for('login'))
    finally:
        cursor.close()
        db.close()

@app.route('/session')
@ensure_logged_in
def session_page():
    return f"<html>Hello, {escape(session['username'])}! <a href='/logout'>Logout</a></html>"

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=False)
