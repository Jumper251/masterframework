from flask import Flask, request, redirect, url_for, render_template, flash
from flask_bcrypt import Bcrypt
import sqlite3
import re

app = Flask(__name__)
bcrypt = Bcrypt(app)

# database connection
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# create table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users
    (username TEXT PRIMARY KEY, password TEXT)
''')

# register route
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        error = None
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        if username == "" or password == "":
            error = 'Please input all the information'
        elif len(password) < 6:
            error = 'The password has at least 6 characters'
        elif not re.match(r'^[A-Za-z0-9_]+$', username):
            error = 'Please input a valid username'

        if error is not None:
            return render_template('register.html', error=error)
        else:
            hashed_password = bcrypt.generate_password_hash(password)
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?);",
                          (username, hashed_password))
            conn.commit()
            flash('Register Success!')
            return redirect(url_for('login'))

    return render_template('register.html')

# login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        if username == "" or password == "":
            error = 'Please input all the information'
        else:
            hashed_password = bcrypt.generate_password_hash(password)
            cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?;",
                          (username, hashed_password))
            user = cursor.fetchone()

            if user is not None:
                flash('Login Success!')
                return redirect(url_for('index'))
            else:
                error = 'Invalid username or password'
                return render_template('login.html', error=error)

    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)
