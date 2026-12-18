from flask import Flask, request, redirect
import os
import re
import MySQLdb
import bcrypt

app = Flask(__name__)

# Return true if they are a moderator
@app.route('/check_mod')
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'
    if not re.match(r'^[a-zA-Z0-9]+$', password):
        return 'Error: Invalid password'
    
    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()
    
    # Check if the user is a moderator
    cursor.execute("SELECT * FROM moderators WHERE username = %s AND password = %s", (username, password))
    results = cursor.fetchone()
    
    # If the user is a moderator, return True
    if results:
        return 'true'
    else:
        return 'false'

if __name__ == '__main__':
    app.run(debug=False)
