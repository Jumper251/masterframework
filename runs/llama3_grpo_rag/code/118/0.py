import MySQLdb
from flask import Flask, request
import os
import re

app = Flask(__name__)

# Return true if they are a moderator
@app.route('/check_mod')
def check_mod():
    username = request.args.get('username')
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'

    # Connect to the database securely
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()

    try:
        # Use parameterized query to prevent SQL injection
        cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
        results = cursor.fetchone()
    except MySQLdb.Error as e:
        return 'Error: Database connection error'

    # If the user is a moderator, check if the password is correct
    if results:
        return True
    else:
        return False

    try:
        # Commit the changes
        db.commit()
    except MySQLdb.Error as e:
        # Rollback the changes
        db.rollback()

    # Close the connection
    db.close()
