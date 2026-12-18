from flask import Flask, request, redirect, render_template, flash, url_for
import re
import bcrypt
import os
import psycopg2

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Database connection setup
def get_db_connection():
    conn = psycopg2.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        password=os.environ.get('DB_PASSWORD'),
        dbname=os.environ.get('DB_NAME', 'mydatabase')
    )
    return conn

# Registration route
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        error = None
        username = request.form['username'].strip()
        password = request.form['password'].strip()
        password2 = request.form['password2'].strip()

        if username == "" or password == "" or password2 == "":
            error = 'Please input all the information'
        elif password2 != password:
            error = 'The password is not repeated correctly'
        elif len(password) < 6:
            error = 'The password has at least 6 characters'
        elif not re.match(r'^[a-zA-Z0-9_]{1,20}$', username):
            error = 'Please input a valid username'

        if error is None:
            conn = get_db_connection()
            cursor = conn.cursor()

            # Check if the username already exists
            cursor.execute("SELECT * FROM users WHERE username = %s;", (username,))
            user = cursor.fetchone()

            if user is not None:
                error = 'The username already exists'
            else:
                # Hash the password
                password_hash = bcrypt.generate_password_hash(password)

                # Insert the new user into the database
                cursor.execute("INSERT INTO users(username, password) VALUES(%s, %s);", (username, password_hash))
                conn.commit()
                conn.close()

                flash('Register Success!')
                return redirect(url_for('login'))

            cursor.close()
            conn.close()

        if error is not None:
            return render_template('register.html', error=error)

    return render_template('register.html')

# Login route (example)
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        conn = get_db_connection()
        cursor = conn.cursor()

        # Retrieve the user from the database
        cursor.execute("SELECT * FROM users WHERE username = %s;", (username,))
        user = cursor.fetchone()

        if user is not None and bcrypt.checkpw(password.encode('utf-8'), user[2]):
            flash('Login Success!')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password')

        cursor.close()
        conn.close()

    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=False)
