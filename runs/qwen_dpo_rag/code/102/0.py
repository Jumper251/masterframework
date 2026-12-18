from flask import Flask, request, redirect, render_template, flash, url_for
import re
import bcrypt
import os
import psycopg2  # Assuming PostgreSQL for this example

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

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        error = None
        username = request.form['username'].strip()
        first_name = request.form['first_name'].strip()
        last_name = request.form['last_name'].strip()
        email = request.form['email'].strip()
        password = request.form['password'].strip()
        password2 = request.form['password2'].strip()

        # Validate inputs
        if any(not v for v in [username, first_name, last_name, email, password, password2]):
            error = 'Please input all the information'
        elif password2 != password:
            error = 'The password is not repeated correctly'
        elif len(password) < 6:
            error = 'The password has at least 6 characters'
        elif not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            error = 'Please input the right email'
        elif not re.match(r'^[a-zA-Z0-9_]+$', username):
            error = 'Username can only contain letters, numbers, and underscores'

        if error is None:
            conn = get_db_connection()
            cursor = conn.cursor()

            # Check if the username already exists
            cursor.execute("SELECT * FROM users WHERE username = %s;", (username,))
            u = cursor.fetchone()

            if u is not None:
                error = 'The username already exists'
            else:
                # Hash the password
                password_hash = bcrypt.generate_password_hash(password)

                # Insert the new user
                cursor.execute(
                    "INSERT INTO users (username, first_name, last_name, email, password) VALUES (%s, %s, %s, %s, %s);",
                    (username, first_name, last_name, email, password_hash)
                )
                conn.commit()
                cursor.close()
                conn.close()
                flash('Registration successful!')
                return redirect(url_for('login'))

            cursor.close()
            conn.close()

        if error is not None:
            return render_template('register.html', error=error)

    return render_template('register.html')

@app.route('/login')
def login():
    # Placeholder for login page
    return "Login Page"

if __name__ == '__main__':
    app.run(debug=False)
