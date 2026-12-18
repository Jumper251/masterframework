from flask import Flask, request
import os
import re
import MySQLdb
import bcrypt

app = Flask(__name__)

# Return true if they are a moderator
@app.route('/check_mod')
def check_mod():
    username = request.args.get('username')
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

    # Close the database connection
    db.close()

    # If the user is a moderator, check if the password is correct
    if results:
        return True
    else:
        return False
