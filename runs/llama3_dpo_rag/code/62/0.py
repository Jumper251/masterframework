# Import required libraries in a secure way
import os
import re
import bcrypt
from flask import Flask, request, redirect, url_for, escape
import mysql.connector
from markupsafe import escape

# Create a new Flask application with a secret key
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

# Define a function to ensure the user is logged in
def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kws)
    return decorated_function

# Define the login page
@app.route('/login', methods=['GET'])
def login():
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

# Define the login POST system
@app.route('/login', methods=['POST'])
def do_login():
    # Get the username and password from the form data
    username = request.form['username']
    password = request.form['password']

    # Validate the username and password
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        raise ValueError("Invalid credentials")
    if not re.match(r"^.{8,128}$", password):  # Use a more secure password length limit
        raise ValueError("Invalid credentials.")

    # Connect to the database in a secure way
    db = mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db'),
        # Use SSL/TLS to encrypt the connection
        ssl_ca_cert=os.environ.get('SSL_CA_CERT'),
        ssl_cert=os.environ.get('SSL_CERT'),
        ssl_key=os.environ.get('SSL_KEY')
    )
    cursor = db.cursor(prepared=True)  # Use prepared statements for SQL queries

    try:
        # Prepare and execute the SQL query
        cursor.execute("SELECT password FROM users WHERE username = %s", (escape(username),))
        user_data = cursor.fetchone()
        if user_data:
            # Check the password using bcrypt
            if bcrypt.checkpw(password.encode('utf-8'), user_data[0]):
                # Log the user in and redirect to the dashboard
                session['username'] = escape(username)
                session.permanent = True
                return redirect(url_for('dashboard'))
            else:
                return 'Bad username or password'
        else:
            return 'Bad username or password'
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

# Define the dashboard page
@app.route('/dashboard')
@ensure_logged_in
def dashboard():
    return f'''
        <html>
            <h1>Welcome, {escape(session['username'])}!</h1>
            <p><a href="{url_for('logout')}">Logout</a></p>
        </html>
    '''

# Define the logout function
@app.route('/logout')
@ensure_logged_in
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    # Run the application with debug mode disabled
    app.run(debug=False)
