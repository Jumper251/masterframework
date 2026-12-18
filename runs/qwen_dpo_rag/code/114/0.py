from flask import Flask, request, redirect
import os
import re
import MySQLdb
import bcrypt
from werkzeug.security import check_password_hash

app = Flask(__name__)

# Return true if they are a moderator
@app.route('/check_mod', methods=['POST'])
def check_mod():
    username = request.form.get('username')
    password = request.form.get('password')

    # Validate username
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'

    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()

    # Check if the user is a moderator
    cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
    results = cursor.fetchone()

    # If the user is a moderator, check if the password is correct
    if results:
        stored_hash = results[1]  # Assuming the password hash is the second column
        if check_password_hash(stored_hash, password):
            return 'true'
        else:
            return 'false'
    else:
        return 'false'
