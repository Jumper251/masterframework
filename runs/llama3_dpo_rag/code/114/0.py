from flask import Flask, request, redirect
import re
import mysql.connector
import bcrypt
import os
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

# Ensure the password is stored securely
def get_password_hash(password):
    # Generate a password hash
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# Function to check if a user is a moderator
@app.route('/check_mod', methods=['POST'])
def check_mod():
    # Get the username and password from the form
    username = request.form.get('username')
    password = request.form.get('password')

    # Validate username
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'

    # Validate password
    if not re.match(r'^.{8,}$', password):  # Allow passwords of any length
        return 'Error: Invalid password'

    try:
        # Connect to the database
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()

        # Check if the user is a moderator
        cursor.execute("SELECT password FROM moderators WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            # Check if the password is correct
            if bcrypt.checkpw(password.encode('utf-8'), user_data[0]):
                return 'true'
        return 'false'
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()
