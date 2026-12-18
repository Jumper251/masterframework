from flask import Flask, request, redirect, session
import bcrypt
import sqlite3
from markupsafe import escape

app = Flask(__name__)

# SQLite database file
DATABASE = 'users.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    return conn

def check_password_hash(stored_hash, provided_password):
    return bcrypt.checkpw(provided_password.encode('utf-8'), stored_hash.encode('utf-8'))

def validate_credentials(username, password):
    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute('''
            SELECT password
            FROM users
            WHERE username =?
        ''', (username,))
        stored_hash = cur.fetchone()
        if stored_hash and check_password_hash(stored_hash[0], password):
            session['username'] = username
            session.permanent = True
            return True
        else:
            return False
    except sqlite3.Error as e:
        print(f'Error validating credentials: {e}')
        return False
    finally:
        conn.close()

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    if validate_credentials(username, password):
        return redirect('/session')
    else:
        return 'Invalid username or password'

@app.route('/session')
def session_page():
    return 'Welcome,'+ escape(session['username'])

if __name__ == '__main__':
    app.run(debug=False)
