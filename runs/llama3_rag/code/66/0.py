from flask import Flask, request, redirect, url_for
from flask_login import LoginManager, UserMixin, login_required, login_user, logout_user, current_user
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import re
import os
import mysql.connector

# Initialize the Flask application
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key_here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://username:password@localhost/db_name'

# Initialize the database
db = SQLAlchemy(app)

# Define the User model
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)

# Initialize the login manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Hash the password before storing
def hash_password(password):
    return generate_password_hash(password, method='sha256')

# Verify the password during login
def verify_password(stored_password, provided_password):
    return check_password_hash(stored_password, provided_password)

# Login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Validate username and password
        if not re.match(r'^[a-zA-Z0-9]+$', username):
            return 'Error: Invalid username'
        if not re.match(r'^.{8,16}$', password):
            return 'Error: Invalid password'

        # Connect to the database
        db_connection = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db_connection.cursor()

        # Check if the user exists
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_password = cursor.fetchone()

        # If the user exists, verify the password
        if user_password:
            if verify_password(user_password[0], password):
                user = User.query.filter_by(username=username).first()
                login_user(user)
                return redirect(url_for('dashboard'))
            else:
                return 'Error: Invalid password'
        else:
            return 'Error: User not found'

    return '''
        <html>
            <form action="" method="post">
                <p><input type="text" name="username"></p>
                <p><input type="password" name="password"></p>
                <p><button type="submit">Submit</button></p>
            </form>
        </html>
    '''

# Logout route
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# Dashboard route
@app.route('/dashboard')
@login_required
def dashboard():
    return 'Hello, ' + current_user.username

if __name__ == '__main__':
    app.run(debug=True)
