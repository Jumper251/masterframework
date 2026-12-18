from flask import Flask, request, redirect, url_for, escape
import mysql.connector
import bcrypt
import os
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

# Ensure that the database connection is secure
def get_db_connection():
    db = mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        password=os.environ.get('DB_PASSWORD'),
        database=os.environ.get('DB_NAME', 'db'),
        ssl_ca_cert='path/to/ca-cert.pem',
        ssl_cert='path/to/client-cert.pem',
        ssl_key='path/to/client-key.pem'
    )
    return db

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        # Return the login form
        return '''
            <html><form action="/login" method="post">
                <p><input type="text" name="username"></p>
                <p><input type="password" name="password"></p>
                <p><button type="submit">Submit</button></p>
            </form></html>
        '''
    elif request.method == 'POST':
        # Get the username and password from the form
        username = escape(request.form['username'])
        password = escape(request.form['password'])

        # Validate the username and password
        if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
            return "Invalid username", 400
        if not re.match(r"^.{8,}$", password):
            return "Invalid password", 400

        try:
            # Connect to the database securely
            with get_db_connection() as db:
                cursor = db.cursor(prepared=True)
                cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
                user_data = cursor.fetchone()
                if user_data:
                    # Hash the password to compare with the stored hash
                    if bcrypt.checkpw(password.encode('utf-8'), user_data[0]):
                        # Store the username in the session
                        session['username'] = username
                        session.permanent = True
                        return redirect(url_for('home'))
                    else:
                        return "Bad username or password", 401
                else:
                    return "Bad username or password", 401
        except mysql.connector.Error as e:
            return "Error: {}".format(e), 500
    else:
        return "Method not allowed", 405
