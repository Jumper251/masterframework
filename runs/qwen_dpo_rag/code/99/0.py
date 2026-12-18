from flask import Flask, request, redirect, render_template, flash, url_for
import re
import bcrypt
import os
from werkzeug.security import check_password_hash
from your_database_module import get_db_cursor  # Assume this function provides a secure database connection

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Set a secure secret key for session management

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        error = None
        username = request.form['username'].strip()
        password = request.form['password'].strip()
        password2 = request.form['password2'].strip()

        # Validate input
        if username == "" or password == "" or password2 == "":
            error = 'Please input all the information'
        elif password2 != password:
            error = 'The password is not repeated correctly'
        elif len(password) < 6:
            error = 'The password has at least 6 characters'
        elif not re.match(r'^[A-Za-z0-9_]+$', username):
            error = 'Invalid username. Only alphanumeric characters and underscores are allowed.'

        if error is None:
            # Check if the username already exists
            cursor = get_db_cursor()
            cursor.execute("SELECT * FROM users WHERE username = %s;", (username,))
            u = cursor.fetchone()

            if u is not None:
                error = 'The username already exists'
            else:
                # Hash the password
                password_hash = bcrypt.generate_password_hash(password)

                # Insert the new user into the database
                try:
                    cursor.execute("INSERT INTO users(username, password) VALUES(%s, %s);", (username, password_hash))
                    cursor.connection.commit()
                    flash('Register Success!')
                    return redirect(url_for('login'))
                except Exception as e:
                    cursor.connection.rollback()
                    error = 'An error occurred while registering. Please try again later.'

        if error is not None:
            return render_template('register.html', error=error)

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        cursor = get_db_cursor()
        cursor.execute("SELECT * FROM users WHERE username = %s;", (username,))
        user = cursor.fetchone()

        if user and check_password_hash(user['password'], password):
            # Successful login
            flash('Login successful!')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password.')

    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=False)  # Never run with debug=True in production
